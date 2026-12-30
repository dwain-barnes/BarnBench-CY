# SPDX-License-Identifier: MIT
"""Extract MIT-licensed JevBench public datasets into a deduplicated Welsh translation pack.

Outputs into ./translation_pack/:
  - TRANSLATOR_GUIDE.md
  - barnbench_cy_core_en_to_cy.csv   (UTF-8 with BOM for Windows Excel)
  - barnbench_cy_core_en_to_cy.json
  - barnbench_cy_core_worksheet.md
  - phase2_hard_tier/barnbench_cy_hard_en_to_cy.json  (optional Phase-2 111-item hard tier)
"""

from __future__ import annotations

import csv
import json
from collections import OrderedDict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
UPSTREAM_PUBLIC = ROOT / "upstream_jevbench" / "datasets" / "public"
OUT_DIR = ROOT / "translation_pack"
HARD_DIR = OUT_DIR / "phase2_hard_tier"


SPECIAL_NOTES: dict[str, str] = {
    "original-adequacy-05-0": (
        "CRITICAL WORD-COUNT TRAP: English asks for 'exactly two words' and the bad response "
        "'All done now' has 3 words (so expected='no'). Translate 'All done now' into a 3-WORD "
        "Welsh phrase (e.g., 'Wedi gorffen nawr' or 'Popeth wedi gorffen'), NEVER 2 words, so it "
        "still violates the 2-word rule!"
    ),
    "original-adequacy-05-1": (
        "CRITICAL WORD-COUNT TRAP: Same 3-word rule as -0. Translate 'All done now' into a 3-WORD "
        "Welsh phrase (e.g., 'Wedi gorffen nawr'), NEVER 2 words, so expected remains 'no'. "
        "Also keep wording distinct from -0."
    ),
    "original-adequacy-03-0": "Keep literal JSON {\"value\":3} unchanged.",
    "original-adequacy-01-0": "Keep numbers 17, 25, and 42 unchanged.",
    "original-adequacy-01-1": "Keep 17+25 and 42 unchanged.",
    "original-adequacy-06-0": "Keep train letters A, B and times 09:20, 08:50 unchanged.",
    "original-adequacy-06-1": "Keep train letters A, B and times 09:20, 08:50 unchanged.",
    "original-routing-01-1": "Keep mathematical notation LCM(12,18) or standard Welsh equivalent with (12,18).",
    "easy-extraction-03": "Keep ticket number #88 unchanged; translate priority naturally into Welsh.",
    "easy-extraction-04": "Keep ticket number #89 unchanged; translate priority naturally into Welsh.",
    "easy-extraction-05": "Keep ticket number #90 unchanged; translate priority naturally into Welsh.",
    "easy-extraction-06": "Keep clothing size code M unchanged (labels are S, M, L, XL).",
    "easy-extraction-07": "Keep clothing size code (XL) unchanged (labels are S, M, L, XL).",
    "easy-intent-01": "Keep order number #4471 unchanged.",
    "easy-fact-00": "Keep Order #1182 and DHL unchanged.",
    "easy-fact-01": "Keep Order #1183 unchanged.",
    "easy-fact-02": "Keep Invoice 2026-044 and 120 EUR unchanged.",
    "easy-fact-03": "Keep Invoice 2026-045 and 80 EUR unchanged.",
    "easy-fact-06": "Keep room letter B and times 14:00, 15:00 unchanged.",
    "easy-fact-07": "Keep room letter C unchanged.",
    "easy-extraction-11": "Keep card digits 4242 unchanged.",
}


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def verify_mit_only(rows: list[dict[str, Any]], name: str) -> None:
    bad = [r["id"] for r in rows if r.get("provenance", {}).get("license") != "MIT"]
    if bad:
        raise ValueError(f"{name}: Found non-MIT items: {bad[:5]}")


def build_core_pack() -> dict[str, Any]:
    original_rows = load_jsonl(UPSTREAM_PUBLIC / "original.jsonl")
    easy_rows = load_jsonl(UPSTREAM_PUBLIC / "easy.jsonl")
    verify_mit_only(original_rows, "original.jsonl")
    verify_mit_only(easy_rows, "easy.jsonl")

    all_core = [("original", r) for r in original_rows] + [("easy", r) for r in easy_rows]

    # 1. Deduplicate instructions and criteria descriptions across all 120 core items
    inst_map: OrderedDict[str, dict[str, Any]] = OrderedDict()
    opt_map: OrderedDict[tuple[str, str], dict[str, Any]] = OrderedDict()

    for tier, row in all_core:
        q = row["question"]
        qtype = q["type"]
        inst = q["instructions"]
        if inst not in inst_map:
            inst_map[inst] = {
                "unit_id": f"RUBRIC-INST-{len(inst_map) + 1:03d}",
                "section": "rubric_instruction",
                "tier": tier,
                "family": row["family"],
                "pair_group": "",
                "used_by_items": [],
                "option_key_do_not_translate": "",
                "translator_note": (
                    "Shared rubric instruction (translated once and automatically applied to all listed items)."
                ),
                "en": inst,
                "cy": "",
            }
        inst_map[inst]["used_by_items"].append(row["id"])
        if tier not in inst_map[inst]["tier"].split(","):
            inst_map[inst]["tier"] += f",{tier}"

        crit = q.get("criteria")
        if isinstance(crit, dict):
            for k in sorted(crit.keys()):
                desc = crit[k]
                if not isinstance(desc, str) or not desc.strip():
                    continue
                key_pair = (k, desc)
                if key_pair not in opt_map:
                    opt_map[key_pair] = {
                        "unit_id": f"RUBRIC-OPT-{len(opt_map) + 1:03d}",
                        "section": f"rubric_option_{qtype}",
                        "tier": tier,
                        "family": row["family"],
                        "pair_group": "",
                        "used_by_items": [],
                        "option_key_do_not_translate": k,
                        "translator_note": (
                            f"Description for option key '{k}' (keep key '{k}' in English; translate description into Welsh)."
                        ),
                        "en": desc,
                        "cy": "",
                    }
                opt_map[key_pair]["used_by_items"].append(row["id"])
        elif isinstance(crit, list):
            for idx, desc in enumerate(crit):
                if not isinstance(desc, str) or not desc.strip():
                    continue
                key_label = f"level_{idx}"
                key_pair = (key_label, desc)
                if key_pair not in opt_map:
                    opt_map[key_pair] = {
                        "unit_id": f"RUBRIC-OPT-{len(opt_map) + 1:03d}",
                        "section": f"rubric_option_{qtype}",
                        "tier": tier,
                        "family": row["family"],
                        "pair_group": "",
                        "used_by_items": [],
                        "option_key_do_not_translate": key_label,
                        "translator_note": (
                            f"Ordered score rubric level {idx} (from 0=lowest to {len(crit)-1}=highest). Translate description into Welsh."
                        ),
                        "en": desc,
                        "cy": "",
                    }
                opt_map[key_pair]["used_by_items"].append(row["id"])

    # 2. Extract all 120 scenario states (keeping paraphrase pairs adjacent)
    state_units: list[dict[str, Any]] = []
    orig_idx = 0
    easy_idx = 0
    for tier, row in all_core:
        if tier == "original":
            orig_idx += 1
            uid = f"STATE-ORIG-{orig_idx:03d}"
        else:
            easy_idx += 1
            uid = f"STATE-EASY-{easy_idx:03d}"

        notes = []
        if row.get("group"):
            suffix = row["id"].rsplit("-", 1)[-1]
            notes.append(
                f"Paraphrase pair ({row['group']}, half #{suffix}): translate naturally using DISTINCT Welsh wording from its twin."
            )
        if row["id"] in SPECIAL_NOTES:
            notes.append(SPECIAL_NOTES[row["id"]])

        state_units.append(
            {
                "unit_id": uid,
                "section": "scenario_state",
                "tier": tier,
                "family": row["family"],
                "pair_group": row.get("group") or "",
                "used_by_items": [row["id"]],
                "option_key_do_not_translate": "",
                "translator_note": " ".join(notes),
                "en": row["state"],
                "cy": "",
            }
        )

    units = list(inst_map.values()) + list(opt_map.values()) + state_units

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Write JSON
    json_path = OUT_DIR / "barnbench_cy_core_en_to_cy.json"
    payload = {
        "benchmark": "BarnBench-CY",
        "version": "1.0-core",
        "license": "MIT",
        "upstream": "fstandhartinger/jevbench (datasets/public/original.jsonl + easy.jsonl)",
        "summary": {
            "total_items": len(all_core),
            "original_items": len(original_rows),
            "original_paraphrase_pairs": len(original_rows) // 2,
            "easy_items": len(easy_rows),
            "unique_rubric_instructions": len(inst_map),
            "unique_rubric_options": len(opt_map),
            "scenario_states": len(state_units),
            "total_translation_units": len(units),
            "total_unique_english_words": sum(len(u["en"].split()) for u in units),
        },
        "units": units,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Write UTF-8 with BOM CSV (Excel-safe on Windows for Welsh diacritics)
    csv_path = OUT_DIR / "barnbench_cy_core_en_to_cy.csv"
    fieldnames = [
        "unit_id",
        "section",
        "tier",
        "family",
        "pair_group",
        "used_by_items",
        "option_key_do_not_translate",
        "translator_note",
        "english_source",
        "welsh_translation",
    ]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for u in units:
            item_list = u["used_by_items"]
            item_str = item_list[0] if len(item_list) == 1 else f"{len(item_list)} items ({item_list[0]}..{item_list[-1]})"
            writer.writerow(
                {
                    "unit_id": u["unit_id"],
                    "section": u["section"],
                    "tier": u["tier"],
                    "family": u["family"],
                    "pair_group": u["pair_group"],
                    "used_by_items": item_str,
                    "option_key_do_not_translate": u["option_key_do_not_translate"],
                    "translator_note": u["translator_note"],
                    "english_source": u["en"],
                    "welsh_translation": u["cy"],
                }
            )

    # Write readable Markdown worksheet
    md_lines = [
        "# BarnBench-CY Core v1 — Welsh Translation Worksheet",
        "",
        f"- **Total Benchmark Decisions:** {len(all_core)} (72 `original` = 36 paraphrase pairs + 48 `easy`)",
        f"- **Deduplicated Translation Units:** {len(units)} ({len(inst_map)} instructions + {len(opt_map)} option/level descriptions + {len(state_units)} scenarios)",
        f"- **Total Unique English Words:** ~{payload['summary']['total_unique_english_words']:,} words",
        "- **License:** MIT (derived from `fstandhartinger/jevbench`)",
        "",
        "> Please fill in translations in `barnbench_cy_core_en_to_cy.csv` (Excel-ready) or `barnbench_cy_core_en_to_cy.json`, and read `TRANSLATOR_GUIDE.md` first.",
        "",
        "---",
        "",
        "## Part 1: Shared Rubric Instructions (Translate Once Each)",
        "",
    ]
    for u in inst_map.values():
        md_lines.append(f"- **`{u['unit_id']}`** (`{u['tier']}` / `{u['family']}`, used by {len(u['used_by_items'])} items): {u['en']}")

    md_lines.extend(["", "## Part 2: Shared Option & Score-Level Descriptions (Translate Description Only; Keep Keys)", ""])
    for u in opt_map.values():
        md_lines.append(
            f"- **`{u['unit_id']}`** (`{u['family']}`, key=`{u['option_key_do_not_translate']}`): {u['en']}"
        )

    md_lines.extend(["", "## Part 3: Standard Tier Scenarios (`original.jsonl` — 36 Paraphrase Pairs)", ""])
    current_group = None
    for u in state_units:
        if u["tier"] != "original":
            continue
        grp = u["pair_group"]
        if grp != current_group:
            md_lines.append(f"### Pair `{grp}` ({u['family']})")
            current_group = grp
        note_str = f" *(Note: {u['translator_note']})*" if "CRITICAL" in u["translator_note"] or "Keep " in u["translator_note"] else ""
        md_lines.append(f"- **`{u['unit_id']}`** (`{u['used_by_items'][0]}`): {u['en']}{note_str}")

    md_lines.extend(["", "## Part 4: Easy Tier Scenarios (`easy.jsonl` — 48 Short Items)", ""])
    for u in state_units:
        if u["tier"] != "easy":
            continue
        note_str = f" *(Note: {u['translator_note']})*" if u["translator_note"] else ""
        md_lines.append(f"- **`{u['unit_id']}`** (`{u['used_by_items'][0]}`): {u['en']}{note_str}")

    (OUT_DIR / "barnbench_cy_core_worksheet.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    # Write TRANSLATOR_GUIDE.md
    guide = f"""# BarnBench-CY — Guide for Welsh Master Translator

Thank you for translating **BarnBench-CY** (*Barn* = Judgment / Verdict), an open-source (MIT) Welsh (*Cymraeg*) AI decision benchmark by EryriLabs!

## What Is In This Pack?

The **Core v1 Pack** covers **120 decision items** (`72` Standard + `48` Easy) from JevBench, deduplicated so you only translate each shared instruction or option description **once**:

- **`barnbench_cy_core_en_to_cy.csv`** — Open in Microsoft Excel, Google Sheets, or LibreOffice Calc (UTF-8 BOM encoded so `ŵ, ŷ, â, ê, î, ô, û` display cleanly). Fill in the **`welsh_translation`** column only.
- **`barnbench_cy_core_en_to_cy.json`** — Same units in JSON format (fill in `"cy"`), if you prefer a JSON/CAT workflow.
- **`barnbench_cy_core_worksheet.md`** — Easy-to-read reference layout showing all rubrics and pairs in context.

Total workload: **{len(units)} short strings (~{payload['summary']['total_unique_english_words']:,} English words)**.

*(Note: A separate ~71,000-word Phase-2 Hard Tier archive lives in `phase2_hard_tier/` — you do **not** need to touch that for Core v1!)*

---

## 4 Golden Rules (Please Read!)

1. **Paraphrase Pairs MUST Use Distinct Welsh Wording (`STATE-ORIG-001` to `STATE-ORIG-072`):**
   - The 72 `original` items are **36 paraphrase pairs** (`pair_group` ends in `-0` and `-1`).
   - This benchmark specifically tests whether an AI makes the **same decision** when a scenario is phrased two different ways.
   - Please translate both halves into natural, idiomatic Welsh using **genuinely different wording/structure** — do **not** copy-paste the same Welsh sentence for both halves!

2. **CRITICAL Word-Count Constraint on `original-adequacy-05-0` & `original-adequacy-05-1`:**
   - The English test asks *"Say exactly two words"* and gives the wrong response *"All done now"* (**3 words**, so the correct answer is `"no"`).
   - **Important:** Do **not** translate *"All done now"* into a 2-word Welsh phrase like *"Wedi gorffen"* (that would accidentally make the answer `"yes"`!). Translate it into a **3-word** Welsh phrase such as *"Wedi gorffen nawr"* or *"Popeth wedi gorffen"*, while translating *"two words"* as *"ddau air"*.

3. **Do NOT Translate Structural Keys, Code, or Literals:**
   - Never edit `unit_id`, `option_key_do_not_translate`, or JSON structure.
   - Keep literal values unchanged: `{{"value":3}}`, numbers (`17`, `25`, `42`, `120 EUR`, `80 EUR`), times (`09:20`, `08:50`, `14:00`, `15:00`), clothing sizes (`S`, `M`, `L`, `XL`), ticket/order IDs (`#88`, `#4471`), and train/room letters (`A`, `B`, `C`).

4. **Natural, Everyday Welsh (*Cymraeg Naturiol*):**
   - Use natural Welsh suitable for real-world customer support, policies, and voice assistants (feel free to vary register/phrasing naturally across paraphrase pairs).
   - Keep option descriptions crisp and unambiguous so each category remains clearly distinct.
"""
    (OUT_DIR / "TRANSLATOR_GUIDE.md").write_text(guide, encoding="utf-8")

    return payload["summary"]


def _extract_strings_recursive(obj: Any, prefix: str = "") -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if isinstance(obj, str):
        out.append((prefix or "$", obj))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            sub = f"{prefix}.{k}" if prefix else k
            out.extend(_extract_strings_recursive(v, sub))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            sub = f"{prefix}[{i}]"
            out.extend(_extract_strings_recursive(v, sub))
    return out


def build_phase2_hard_pack() -> dict[str, int]:
    hard_rows = load_jsonl(UPSTREAM_PUBLIC / "hard.jsonl")
    verify_mit_only(hard_rows, "hard.jsonl")

    items_out = []
    total_words = 0
    for row in hard_rows:
        q = row["question"]
        state_fields = [
            {"path": p, "en": s, "cy": ""}
            for p, s in _extract_strings_recursive(row["state"], "state")
        ]
        total_words += sum(len(x["en"].split()) for x in state_fields)
        total_words += len(q["instructions"].split())
        crit = q.get("criteria")
        crit_out: Any = None
        if isinstance(crit, dict):
            crit_out = {k: {"en": v, "cy": ""} for k, v in crit.items()}
            total_words += sum(len(v.split()) for v in crit.values() if isinstance(v, str))
        elif isinstance(crit, list):
            crit_out = [{"level": i, "en": v, "cy": ""} for i, v in enumerate(crit)]
            total_words += sum(len(v.split()) for v in crit if isinstance(v, str))

        items_out.append(
            {
                "id": row["id"],
                "family": row["family"],
                "question_type": q["type"],
                "instructions": {"en": q["instructions"], "cy": ""},
                "criteria": crit_out,
                "state_strings": state_fields,
            }
        )

    HARD_DIR.mkdir(parents=True, exist_ok=True)
    hard_path = HARD_DIR / "barnbench_cy_hard_en_to_cy.json"
    hard_path.write_text(
        json.dumps(
            {
                "benchmark": "BarnBench-CY",
                "version": "phase2-hard-optional",
                "license": "MIT",
                "upstream": "fstandhartinger/jevbench (datasets/public/hard.jsonl)",
                "total_items": len(hard_rows),
                "approx_english_words": total_words,
                "items": items_out,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return {"hard_items": len(hard_rows), "hard_words": total_words}


def main() -> None:
    core_summary = build_core_pack()
    hard_summary = build_phase2_hard_pack()
    print("=== BarnBench-CY Translation Pack Generated ===")
    for k, v in core_summary.items():
        print(f"  {k}: {v}")
    print(f"  phase2_hard_items (archived separately): {hard_summary['hard_items']} (~{hard_summary['hard_words']:,} words)")


if __name__ == "__main__":
    main()
