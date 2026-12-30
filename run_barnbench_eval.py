# SPDX-License-Identifier: MIT
"""End-to-end Docker evaluation harness running EryriLabs-Dewis-0.6B through unmodified JevBench CLI."""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import urllib.request

BARNBENCH_ROOT = Path(__file__).resolve().parent
UPSTREAM_ROOT = BARNBENCH_ROOT / "upstream_jevbench"
RESULTS_OUT = BARNBENCH_ROOT / "results" / "v1.0"
RUN_TMP = Path("/tmp/barnbench_runs")
ENDPOINT = "http://127.0.0.1:8089"


def wait_for_health(url: str, timeout_s: float = 120.0) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"{url}/health", timeout=2.0) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(0.5)
    raise RuntimeError(f"Server at {url} did not become healthy within {timeout_s}s")


def warmup_server(url: str) -> None:
    payload = {
        "model": "eryrilabs-dewis-0.6b",
        "state": "Mae'r archeb wedi cyrraedd yn ddiogel.",
        "questions": {
            "decision": {
                "type": "noul",
                "instructions": "A yw'r archeb wedi cyrraedd?",
            }
        },
    }
    data = json.dumps(payload).encode("utf-8")
    for _ in range(2):
        req = urllib.request.Request(
            f"{url}/v1/systemone",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30.0) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Warmup failed with HTTP {resp.status}")


def run_jevbench_split(split_id: str, task_path: Path, env: dict[str, str]) -> dict:
    run_dir = RUN_TMP / split_id
    results_jsonl = run_dir / "results.jsonl"
    raw_dir = run_dir / "raw"
    ledger = run_dir / "ledger.jsonl"
    manifest = run_dir / "manifest.json"
    summary_export = RESULTS_OUT / f"dewis_0.6b_{split_id}_summary.json"

    run_cmd = [
        sys.executable,
        "-m",
        "jevbench.cli",
        "run",
        "--tasks",
        str(task_path),
        "--adapter",
        "typesafe",
        "--endpoint",
        ENDPOINT,
        "--key-env",
        "",
        "--model",
        "eryrilabs-dewis-0.6b",
        "--cost-basis",
        "local_open_weights_gpu",
        "--reserve-usd",
        "0",
        "--cap-usd",
        "1",
        "--results",
        str(results_jsonl),
        "--raw-dir",
        str(raw_dir),
        "--ledger",
        str(ledger),
        "--manifest",
        str(manifest),
    ]
    subprocess.run(run_cmd, env=env, check=True)

    sum_cmd = [
        sys.executable,
        "-m",
        "jevbench.cli",
        "summarize",
        "--tasks",
        str(task_path),
        "--results",
        str(results_jsonl),
        "--ledger",
        str(ledger),
        "--public-export",
        str(summary_export),
    ]
    subprocess.run(sum_cmd, env=env, check=True, stdout=subprocess.DEVNULL)
    return json.loads(summary_export.read_text(encoding="utf-8"))


def summarize_pooled(pooled_id: str, task_paths: list[Path], result_files: list[Path], env: dict[str, str]) -> dict:
    pooled_dir = RUN_TMP / pooled_id
    pooled_dir.mkdir(parents=True, exist_ok=True)
    pooled_results = pooled_dir / "results.jsonl"
    with pooled_results.open("w", encoding="utf-8") as out_fh:
        for rf in result_files:
            out_fh.write(rf.read_text(encoding="utf-8"))

    summary_export = RESULTS_OUT / f"dewis_0.6b_{pooled_id}_summary.json"
    sum_cmd = [
        sys.executable,
        "-m",
        "jevbench.cli",
        "summarize",
        "--tasks",
        ",".join(str(p) for p in task_paths),
        "--results",
        str(pooled_results),
        "--public-export",
        str(summary_export),
    ]
    subprocess.run(sum_cmd, env=env, check=True, stdout=subprocess.DEVNULL)
    return json.loads(summary_export.read_text(encoding="utf-8"))


def main() -> int:
    if RUN_TMP.exists():
        shutil.rmtree(RUN_TMP)
    RUN_TMP.mkdir(parents=True, exist_ok=True)
    RESULTS_OUT.mkdir(parents=True, exist_ok=True)

    env = dict(os.environ)
    env["PYTHONPATH"] = f"{UPSTREAM_ROOT}:/dewis"

    server_proc = subprocess.Popen(
        [
            sys.executable,
            str(BARNBENCH_ROOT / "serve_dewis_systemone.py"),
            "--dewis-code-dir",
            "/dewis",
            "--checkpoint-dir",
            "/dewis/checkpoints/dewis_0.6b_stage3_promoted",
            "--port",
            "8089",
        ],
        env=env,
    )
    try:
        wait_for_health(ENDPOINT, timeout_s=120.0)
        warmup_server(ENDPOINT)
        print("[barnbench] Dewis server healthy & warmed up. Running JevBench CLI...", flush=True)

        splits = {
            "track_a_original_cy": BARNBENCH_ROOT / "datasets" / "public" / "original_cy.jsonl",
            "track_a_easy_cy": BARNBENCH_ROOT / "datasets" / "public" / "easy_cy.jsonl",
            "track_b_original_cy_en_schema": BARNBENCH_ROOT / "datasets" / "public" / "original_cy_en_schema.jsonl",
            "track_b_easy_cy_en_schema": BARNBENCH_ROOT / "datasets" / "public" / "easy_cy_en_schema.jsonl",
            "baseline_original_en": UPSTREAM_ROOT / "datasets" / "public" / "original.jsonl",
            "baseline_easy_en": UPSTREAM_ROOT / "datasets" / "public" / "easy.jsonl",
        }

        summaries = {}
        for sid, path in splits.items():
            print(f"\n--- Running {sid} ({path.name}) ---", flush=True)
            summaries[sid] = run_jevbench_split(sid, path, env)

        # Pooled 120-item summaries for each track
        summaries["track_a_pooled_120_cy"] = summarize_pooled(
            "track_a_pooled_120_cy",
            [splits["track_a_original_cy"], splits["track_a_easy_cy"]],
            [RUN_TMP / "track_a_original_cy" / "results.jsonl", RUN_TMP / "track_a_easy_cy" / "results.jsonl"],
            env,
        )
        summaries["track_b_pooled_120_cy_en_schema"] = summarize_pooled(
            "track_b_pooled_120_cy_en_schema",
            [splits["track_b_original_cy_en_schema"], splits["track_b_easy_cy_en_schema"]],
            [
                RUN_TMP / "track_b_original_cy_en_schema" / "results.jsonl",
                RUN_TMP / "track_b_easy_cy_en_schema" / "results.jsonl",
            ],
            env,
        )
        summaries["baseline_pooled_120_en"] = summarize_pooled(
            "baseline_pooled_120_en",
            [splits["baseline_original_en"], splits["baseline_easy_en"]],
            [RUN_TMP / "baseline_original_en" / "results.jsonl", RUN_TMP / "baseline_easy_en" / "results.jsonl"],
            env,
        )

        scorecard_path = RESULTS_OUT / "dewis_0.6b_scorecard.json"
        scorecard_path.write_text(json.dumps(summaries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        print("\n================ BARNBENCH-CY SCORECARD (EryriLabs-Dewis-0.6B) ================", flush=True)
        header = f"{'Split':<34} {'Acc':>7} {'Valid':>7} {'Brier':>7} {'ECE':>7} {'OrdMAE':>7} {'PairAgr':>8} {'p50ms':>7}"
        print(header)
        print("-" * len(header))
        for sid, s in summaries.items():
            acc = f"{s['accuracy']*100:6.2f}%" if s.get("accuracy") is not None else "   n/a"
            val = f"{s['schema_validity_strict']*100:6.1f}%" if s.get("schema_validity_strict") is not None else "   n/a"
            brier = f"{s['brier_mean']:7.4f}" if s.get("brier_mean") is not None else "    n/a"
            ece_obj = s.get("ece")
            ece_val = ece_obj.get("ece") if isinstance(ece_obj, dict) else ece_obj
            ece = f"{ece_val:7.4f}" if ece_val is not None else "    n/a"
            mae = f"{s['ordinal_mae']:7.4f}" if s.get("ordinal_mae") is not None else "    n/a"
            pc = s.get("paraphrase_consistency") or {}
            pagr = f"{pc['agreement']*100:7.1f}%" if pc.get("agreement") is not None else "     n/a"
            lat = s.get("latency") or {}
            p50_s = lat.get("p50_s") if lat.get("p50_s") is not None else lat.get("p50")
            p50 = f"{p50_s*1000:6.1f}" if p50_s is not None else "    n/a"
            print(f"{sid:<34} {acc:>7} {val:>7} {brier:>7} {ece:>7} {mae:>7} {pagr:>8} {p50:>7}")
        print(f"\nSaved consolidated scorecard -> {scorecard_path}", flush=True)
        return 0
    finally:
        server_proc.terminate()
        try:
            server_proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server_proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
