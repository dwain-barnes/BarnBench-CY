# SPDX-License-Identifier: MIT
"""Rebuild validated BarnBench-CY JevBench-compatible .jsonl splits from completed CSV or JSON translations.

Produces two evaluation tracks:
  1. Full Cymraeg (schema_lang=cy):
       original_cy.jsonl, easy_cy.jsonl
  2. Bilingual Developer Track (schema_lang=en — Welsh state + English instructions/criteria):
       original_cy_en_schema.jsonl, easy_cy_en_schema.jsonl
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
UPSTREAM_ROOT = ROOT / "upstream_jevbench"
UPSTREAM_PUBLIC = UPSTREAM_ROOT / "datasets" / "public"
DEFAULT_TRANSLATIONS = ROOT / "translation_pack" / "barnbench_cy_core_en_to_cy.csv"
DEFAULT_OUT_DIR = ROOT / "datasets" / "public"

if str(UPSTREAM_ROOT) not in sys.path:
    sys.path.insert(0, str(UPSTREAM_ROOT))

from jevbench import validate_data  # noqa: E402


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def load_translations(path: Path, allow_empty_fallback: bool = False) -> dict[str, dict[str, str]]:
    """Return mapping of unit_id -> {'en': ..., 'cy': ..., 'section': ..., 'key': ...}."""
    records: list[dict[str, str]] = []
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                records.append(
                    {
                        "unit_id": row["unit_id"].strip(),
                        "section": row["section"].strip(),
                        "option_key": row.get("option_key_do_not_translate", "").strip(),
                        "en": row["english_source"],
                        "cy": row.get("welsh_translation", "").strip(),
                    }
                )
    elif path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        for u in data["units"]:
            records.append(
                {
                    "unit_id": u["unit_id"],
                    "section": u["section"],
                    "option_key": u.get("option_key_do_not_translate", ""),
                    "en": u["en"],
                    "cy": str(u.get("cy", "")).strip(),
                }
            )
    else:
        raise ValueError(f"Unsupported translation file extension: {path.suffix}")

    missing = [r["unit_id"] for r in records if not r["cy"]]
    if missing and not allow_empty_fallback:
        raise ValueError(
            f"{len(missing)} translation units are still blank (first 5: {missing[:5]}). "
            "Fill them in or pass --self-test for an English round-trip check."
        )

    out: dict[str, dict[str, str]] = {}
    for r in records:
        if not r["cy"] and allow_empty_fallback:
            r["cy"] = r["en"]
        out[r["unit_id"]] = r
    return out


def build_lookup_tables(
    translations: dict[str, dict[str, str]],
    core_json_path: Path,
) -> tuple[dict[str, str], dict[tuple[str, str], str], dict[str, str]]:
    """Build (inst_en->cy, (key, desc_en)->cy, item_id->state_cy)."""
    meta = json.loads(core_json_path.read_text(encoding="utf-8"))
    inst_cy: dict[str, str] = {}
    opt_cy: dict[tuple[str, str], str] = {}
    state_cy: dict[str, str] = {}

    for u in meta["units"]:
        uid = u["unit_id"]
        if uid not in translations:
            raise KeyError(f"Missing unit_id {uid!r} in translation file.")
        cy_text = translations[uid]["cy"]
        sec = u["section"]
        if sec == "rubric_instruction":
            inst_cy[u["en"]] = cy_text
        elif sec.startswith("rubric_option_"):
            opt_cy[(u["option_key_do_not_translate"], u["en"])] = cy_text
        elif sec == "scenario_state":
            for item_id in u["used_by_items"]:
                state_cy[item_id] = cy_text
    return inst_cy, opt_cy, state_cy


def transform_rows(
    rows: list[dict[str, Any]],
    inst_cy: dict[str, str],
    opt_cy: dict[tuple[str, str], str],
    state_cy: dict[str, str],
    full_welsh_schema: bool,
    is_self_test: bool,
) -> list[dict[str, Any]]:
    rebuilt = []
    for row in rows:
        item = copy.deepcopy(row)
        item_id = item["id"]
        item["state"] = state_cy[item_id]

        if full_welsh_schema:
            q = item["question"]
            q["instructions"] = inst_cy[q["instructions"]]
            crit = q.get("criteria")
            if isinstance(crit, dict):
                q["criteria"] = {
                    k: (opt_cy[(k, v)] if isinstance(v, str) and v.strip() else v)
                    for k, v in crit.items()
                }
            elif isinstance(crit, list):
                q["criteria"] = [
                    opt_cy[(f"level_{idx}", v)] if isinstance(v, str) and v.strip() else v
                    for idx, v in enumerate(crit)
                ]

        prov = dict(item.get("provenance", {}))
        prov["license"] = "MIT"
        prov["upstream_source"] = prov.get("source", "fstandhartinger/jevbench")
        prov["source"] = (
            "BarnBench-CY (self-test English passthrough)"
            if is_self_test
            else "BarnBench-CY (Welsh translation of MIT JevBench public split)"
        )
        prov["adapted_by"] = "EryriLabs (Dwain Barnes)"
        prov["language"] = "cy" if not is_self_test else "en-selftest"
        prov["schema_lang"] = "cy" if full_welsh_schema else "en"
        item["provenance"] = prov
        rebuilt.append(item)
    return rebuilt


def write_jsonl(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild and validate BarnBench-CY .jsonl datasets.")
    parser.add_argument("--translations", type=Path, default=DEFAULT_TRANSLATIONS, help="Completed CSV or JSON translation file.")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory for rebuilt .jsonl files.")
    parser.add_argument("--self-test", action="store_true", help="Fallback empty Welsh cells to English and validate in ./build_selftest/.")
    args = parser.parse_args()

    out_dir = ROOT / "build_selftest" if args.self_test else args.out_dir
    core_json = ROOT / "translation_pack" / "barnbench_cy_core_en_to_cy.json"

    translations = load_translations(args.translations, allow_empty_fallback=args.self_test)
    inst_cy, opt_cy, state_cy = build_lookup_tables(translations, core_json)

    orig_rows = load_jsonl(UPSTREAM_PUBLIC / "original.jsonl")
    easy_rows = load_jsonl(UPSTREAM_PUBLIC / "easy.jsonl")

    outputs = {
        "original_cy.jsonl": transform_rows(orig_rows, inst_cy, opt_cy, state_cy, True, args.self_test),
        "easy_cy.jsonl": transform_rows(easy_rows, inst_cy, opt_cy, state_cy, True, args.self_test),
        "original_cy_en_schema.jsonl": transform_rows(orig_rows, inst_cy, opt_cy, state_cy, False, args.self_test),
        "easy_cy_en_schema.jsonl": transform_rows(easy_rows, inst_cy, opt_cy, state_cy, False, args.self_test),
    }

    for fname, rows in outputs.items():
        write_jsonl(rows, out_dir / fname)

    # Validate each track separately using upstream JevBench's canonical validate_data
    print("=== Validating Track A: Full Cymraeg (schema_lang=cy) ===")
    rc_a = validate_data.report(
        [str(out_dir / "original_cy.jsonl"), str(out_dir / "easy_cy.jsonl")],
        sys.stdout,
    )
    print("=== Validating Track B: Bilingual Developer Mode (schema_lang=en) ===")
    rc_b = validate_data.report(
        [str(out_dir / "original_cy_en_schema.jsonl"), str(out_dir / "easy_cy_en_schema.jsonl")],
        sys.stdout,
    )
    return 0 if (rc_a == 0 and rc_b == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
