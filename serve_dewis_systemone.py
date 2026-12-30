# SPDX-License-Identifier: MIT
"""TypeSafe /v1/systemone-compatible HTTP server for EryriLabs-Dewis-0.6B.

Bridges JevBench's unmodified `TypeSafeAdapter` directly to `NativeDewisModel`
(single-pass packed prefill, FP32 readout heads, calibrated temperature scaling,
and full IEEE-754 float64 normalized probability distributions).
"""

from __future__ import annotations

import argparse
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import math
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np
import torch


def _build_question_spec(QuestionSpec: Any, raw_q: dict[str, Any]) -> Any:
    qtype = raw_q["type"]
    instructions = str(raw_q["instructions"])
    criteria = raw_q.get("criteria")

    if qtype == "noul":
        return QuestionSpec(type="noul", instructions=instructions)

    if qtype == "score" and isinstance(criteria, list):
        # JevBench sends ordered score level descriptions as a list and expects
        # probability keys "0", "1", ..., str(k-1). Map index -> description so
        # Dewis reads every rubric level while preserving exact JevBench label keys.
        ordered = OrderedDict((str(i), str(desc)) for i, desc in enumerate(criteria))
        return QuestionSpec(type="score", instructions=instructions, criteria=ordered)

    return QuestionSpec(type=qtype, instructions=instructions, criteria=criteria)


def _format_typesafe_answer(spec: Any, raw_probs: np.ndarray) -> dict[str, Any]:
    keys = spec.option_keys()
    probs = np.maximum(0.0, np.asarray(raw_probs, dtype=np.float64))
    total = float(probs.sum())
    if total <= 0.0 or not math.isfinite(total):
        probs = np.full(len(keys), 1.0 / len(keys), dtype=np.float64)
    else:
        probs = probs / total

    if spec.type == "noul":
        p_yes = float(min(1.0, max(0.0, probs[1])))
        return {
            "type": "noul",
            "noul": p_yes,
            "probability": p_yes,
        }

    prob_map = {k: float(p) for k, p in zip(keys, probs.tolist())}
    best_idx = int(np.argmax(probs))

    if spec.type == "choice":
        return {
            "type": "choice",
            "choice": keys[best_idx],
            "probabilities": prob_map,
            "confidence": float(probs[best_idx]),
        }

    k_count = len(probs)
    exp_idx = float(sum(i * p for i, p in enumerate(probs.tolist())))
    norm_score = exp_idx / (k_count - 1) if k_count > 1 else 0.0
    entropy = float(-sum(p * math.log(max(p, 1e-12)) for p in probs.tolist()))
    max_entropy = math.log(k_count) if k_count > 1 else 1.0
    conf = max(0.0, min(1.0, 1.0 - (entropy / max_entropy)))

    return {
        "type": "score",
        "score": norm_score,
        "expected_index": exp_idx,
        "level": keys[best_idx],
        "probabilities": prob_map,
        "confidence": conf,
    }


def make_handler(model: Any, build_packed_sequence: Any, QuestionSpec: Any, model_name: str):
    class SystemOneHandler(BaseHTTPRequestHandler):
        def _send_json(self, status: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return  # quiet per-request logging

        def do_GET(self) -> None:  # noqa: N802
            if self.path.rstrip("/") == "/health":
                self._send_json(200, {"ok": True, "model": model_name})
            else:
                self._send_json(404, {"error": "not found"})

        def do_POST(self) -> None:  # noqa: N802
            if self.path.rstrip("/") != "/v1/systemone":
                self._send_json(404, {"error": f"unknown endpoint {self.path}"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw_body = self.rfile.read(length)
                req = json.loads(raw_body.decode("utf-8"))
                state = req["state"]
                raw_questions = req["questions"]
                q_items = [
                    (str(name), _build_question_spec(QuestionSpec, q_dict))
                    for name, q_dict in raw_questions.items()
                ]

                if model.device.type == "cuda":
                    torch.cuda.synchronize(model.device)
                t0 = time.perf_counter()
                with torch.inference_mode():
                    packed = build_packed_sequence(
                        model.tokenizer,
                        state,
                        q_items,
                        max_state_tokens=model.config.max_state_tokens,
                    )
                    logits_list = model.forward_packed(packed)
                if model.device.type == "cuda":
                    torch.cuda.synchronize(model.device)
                elapsed_ms = (time.perf_counter() - t0) * 1000.0

                answers = {}
                for (q_name, spec), logits in zip(q_items, logits_list):
                    probs = model.scaler.apply(spec.type, logits.detach().cpu().numpy())
                    answers[q_name] = _format_typesafe_answer(spec, probs)

                self._send_json(
                    200,
                    {
                        "model": model_name,
                        "answers": answers,
                        "usage": {
                            "input_tokens": int(packed.input_ids.shape[0]),
                            "output_tokens": 0,
                        },
                        "latency_ms": round(elapsed_ms, 3),
                        "runtime": {
                            "device": str(model.device),
                            "dtype": str(model.trunk_dtype),
                        },
                    },
                )
            except Exception as exc:
                self._send_json(400, {"error": f"{type(exc).__name__}: {exc}"})

    return SystemOneHandler


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve EryriLabs-Dewis-0.6B via TypeSafe /v1/systemone.")
    parser.add_argument("--dewis-code-dir", type=Path, default=Path("/dewis"))
    parser.add_argument("--checkpoint-dir", type=Path, default=Path("/dewis/checkpoints/dewis_0.6b_stage3_promoted"))
    parser.add_argument("--repo-id", type=str, default=None)
    parser.add_argument("--subfolder", type=str, default="checkpoints/latest")
    parser.add_argument("--device", type=str, default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--dtype", type=str, default="bfloat16", choices=("bfloat16", "float16", "float32"))
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8089)
    parser.add_argument("--model-name", type=str, default="EryriLabs-Dewis-0.6B (stage3_promoted)")
    parser.add_argument("--local-files-only", action="store_true", default=False)
    args = parser.parse_args()

    if str(args.dewis_code_dir) not in sys.path:
        sys.path.insert(0, str(args.dewis_code_dir))

    from dewis_native_loader import load_dewis_checkpoint  # noqa: E402
    from eryri_dewis.formatting import build_packed_sequence  # noqa: E402
    from eryri_dewis.schema import QuestionSpec  # noqa: E402

    dtype_map = {"bfloat16": torch.bfloat16, "float16": torch.float16, "float32": torch.float32}
    print(f"[dewis-server] loading checkpoint from {args.checkpoint_dir} on {args.device} ({args.dtype})...", flush=True)
    t0 = time.perf_counter()
    if args.repo_id:
        model = load_dewis_checkpoint(
            repo_id=args.repo_id,
            subfolder=args.subfolder,
            device=args.device,
            dtype=dtype_map[args.dtype],
            local_files_only=args.local_files_only,
        )
    else:
        model = load_dewis_checkpoint(
            local_dir=args.checkpoint_dir,
            device=args.device,
            dtype=dtype_map[args.dtype],
            local_files_only=args.local_files_only,
        )
    print(f"[dewis-server] loaded in {time.perf_counter() - t0:.2f}s; listening on http://{args.host}:{args.port}", flush=True)

    handler_cls = make_handler(model, build_packed_sequence, QuestionSpec, args.model_name)
    server = HTTPServer((args.host, args.port), handler_cls)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
