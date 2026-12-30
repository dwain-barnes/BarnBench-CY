# BarnBench-CY — Guide for Welsh Master Translator

Thank you for translating **BarnBench-CY** (*Barn* = Judgment / Verdict), an open-source (MIT) Welsh (*Cymraeg*) AI decision benchmark by EryriLabs!

## What Is In This Pack?

The **Core v1 Pack** covers **120 decision items** (`72` Standard + `48` Easy) from JevBench, deduplicated so you only translate each shared instruction or option description **once**:

- **`barnbench_cy_core_en_to_cy.csv`** — Open in Microsoft Excel, Google Sheets, or LibreOffice Calc (UTF-8 BOM encoded so `ŵ, ŷ, â, ê, î, ô, û` display cleanly). Fill in the **`welsh_translation`** column only.
- **`barnbench_cy_core_en_to_cy.json`** — Same units in JSON format (fill in `"cy"`), if you prefer a JSON/CAT workflow.
- **`barnbench_cy_core_worksheet.md`** — Easy-to-read reference layout showing all rubrics and pairs in context.

Total workload: **201 short strings (~1,886 English words)**.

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
   - Keep literal values unchanged: `{"value":3}`, numbers (`17`, `25`, `42`, `120 EUR`, `80 EUR`), times (`09:20`, `08:50`, `14:00`, `15:00`), clothing sizes (`S`, `M`, `L`, `XL`), ticket/order IDs (`#88`, `#4471`), and train/room letters (`A`, `B`, `C`).

4. **Natural, Everyday Welsh (*Cymraeg Naturiol*):**
   - Use natural Welsh suitable for real-world customer support, policies, and voice assistants (feel free to vary register/phrasing naturally across paraphrase pairs).
   - Keep option descriptions crisp and unambiguous so each category remains clearly distinct.
