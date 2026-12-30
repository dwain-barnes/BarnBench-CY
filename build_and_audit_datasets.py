# SPDX-License-Identifier: MIT
"""Audit CSV <-> JSON parity, build canonical BarnBench-CY .jsonl datasets, and emit manifest."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPSTREAM_ROOT = ROOT / "upstream_jevbench"
PACK_DIR = ROOT / "translation_pack"
CSV_PATH = PACK_DIR / "barnbench_cy_core_en_to_cy.csv"
JSON_PATH = PACK_DIR / "barnbench_cy_core_en_to_cy.json"
OUT_DIR = ROOT / "datasets" / "public"
MANIFEST_PATH = ROOT / "datasets" / "manifest_barnbench_cy.json"

if str(UPSTREAM_ROOT) not in sys.path:
    sys.path.insert(0, str(UPSTREAM_ROOT))

from jevbench.tasks import dataset_hash, load_jsonl, sha256_file  # noqa: E402
import rebuild_barnbench_cy as rebuilder  # noqa: E402


def audit_csv_json_parity() -> dict:
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as fh:
        csv_rows = {r["unit_id"].strip(): r for r in csv.DictReader(fh)}
    json_data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    json_rows = {u["unit_id"]: u for u in json_data["units"]}

    if set(csv_rows.keys()) != set(json_rows.keys()):
        raise ValueError("CSV and JSON unit_id sets do not match!")

    mismatches = []
    empty_units = []
    pairs: dict[str, list[str]] = {}
    for uid, jrow in json_rows.items():
        cy_csv = csv_rows[uid]["welsh_translation"].strip()
        cy_json = str(jrow.get("cy", "")).strip()
        if not cy_csv or not cy_json:
            empty_units.append(uid)
        if cy_csv != cy_json:
            mismatches.append((uid, cy_csv, cy_json))
        grp = jrow.get("pair_group")
        if grp:
            pairs.setdefault(grp, []).append(cy_json)

    identical_pairs = [g for g, vals in pairs.items() if len(vals) == 2 and vals[0] == vals[1]]
    if empty_units:
        raise ValueError(f"Found {len(empty_units)} empty units: {empty_units[:5]}")
    if mismatches:
        raise ValueError(f"Found {len(mismatches)} CSV/JSON mismatches: {mismatches[:3]}")
    if identical_pairs:
        raise ValueError(f"Found {len(identical_pairs)} identical paraphrase pairs: {identical_pairs[:5]}")

    return {
        "total_units": len(json_rows),
        "empty_units": 0,
        "csv_json_mismatches": 0,
        "paraphrase_pairs_checked": len(pairs),
        "identical_paraphrase_pairs": 0,
    }


def main() -> int:
    audit = audit_csv_json_parity()
    print("=== CSV <-> JSON Parity Audit ===")
    print(json.dumps(audit, indent=2))

    # Build canonical datasets into datasets/public/
    sys.argv = [
        "rebuild_barnbench_cy.py",
        "--translations",
        str(CSV_PATH),
        "--out-dir",
        str(OUT_DIR),
    ]
    rc = rebuilder.main()
    if rc != 0:
        return rc

    # Emit manifest_barnbench_cy.json with SHA-256 and canonical dataset_hash
    splits = []
    for name, track, fname in [
        ("original_cy", "full_cymraeg", "original_cy.jsonl"),
        ("easy_cy", "full_cymraeg", "easy_cy.jsonl"),
        ("original_cy_en_schema", "bilingual_dev_en_schema", "original_cy_en_schema.jsonl"),
        ("easy_cy_en_schema", "bilingual_dev_en_schema", "easy_cy_en_schema.jsonl"),
    ]:
        fpath = OUT_DIR / fname
        tasks = load_jsonl(str(fpath))
        splits.append(
            {
                "name": name,
                "track": track,
                "path": f"datasets/public/{fname}",
                "n": len(tasks),
                "sha256": sha256_file(str(fpath)),
                "canonical_sha256": dataset_hash(tasks),
                "license": "MIT",
            }
        )

    manifest = {
        "benchmark": "BarnBench-CY",
        "version": "1.0-core",
        "protocol": "jevbench::v1.2-compatible",
        "license": "MIT",
        "upstream": "fstandhartinger/jevbench",
        "audit": audit,
        "splits": splits,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote manifest -> {MANIFEST_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
