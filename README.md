# BarnBench-CY

**A Welsh (*Cymraeg*) adaptation of [JevBench](https://github.com/fstandhartinger/jevbench) for Typed Decision Models**, by [EryriLabs](https://huggingface.co/EryriLabs) ([Dwain Barnes](https://github.com/dwain-barnes)).

> **Upstream Credit & Attribution:** `BarnBench-CY` is built directly upon **[JevBench](https://github.com/fstandhartinger/jevbench)** (*JevBench by [Benchmark Heaven](https://benchmarkheaven.com/jev-models)*), created by **[Florian Standhartinger](https://github.com/fstandhartinger)** and contributors (MIT License). All evaluation logic, calibration metrics, and CLI adapters come from the unmodified JevBench harness, and the Welsh decision tasks in this repository are adapted from JevBench's original public MIT-licensed English decision suite. The `/v1/systemone` typed-decision wire format (`state`, `questions`, `noul` / `choice` / `score`) was originated by **[TypeSafe AI](https://docs.typesafe.ai/api)** (*Jev*). Full attribution details are in [Credits, Attribution & License](#credits-attribution--license) below.

*Barn* = Judgment / Verdict / Ruling in Welsh. `BarnBench-CY` evaluates "System One" typed decision models (such as [`EryriLabs/EryriLabs-Dewis-0.6B`](https://huggingface.co/EryriLabs/EryriLabs-Dewis-0.6B) and any Jev/TypeSafe-compatible system) on structured **`noul`** (binary yes/no), **`choice`** (unordered classification), and **`score`** (ordinal rubric) tasks in Welsh — measuring **typed accuracy**, **probability calibration (Brier / 10-bin ECE)**, **ordinal MAE**, **paraphrase consistency**, **strict schema validity**, and **latency** through unmodified [`fstandhartinger/jevbench`](https://github.com/fstandhartinger/jevbench).

---

## Core v1 Suite (120 MIT-Licensed Decisions)

| Track | File | Items | Canonical `dataset_hash` (SHA-256) |
|---|---|---:|---|
| **Track A — Full Cymraeg (`schema_lang=cy`)** | `datasets/public/original_cy.jsonl` | 72 (36 pairs) | `b6c733cf7c2c699760d0c6d8384a2d23dedbb41de2d4d321854baf3c212ee45c` |
| **Track A — Full Cymraeg (`schema_lang=cy`)** | `datasets/public/easy_cy.jsonl` | 48 | `72b936b18b6e5e33a85f04397fa878332da2d41e7a0c4a18cdb319da95d1eb39` |
| **Track B — Bilingual Dev (`schema_lang=en`)** | `datasets/public/original_cy_en_schema.jsonl` | 72 (36 pairs) | `1b3e24c824c4c10ea5aaae295192d866a8696bd81fe02519b165878bff34fe5b` |
| **Track B — Bilingual Dev (`schema_lang=en`)** | `datasets/public/easy_cy_en_schema.jsonl` | 48 | `596dd8bd11b94f0ff251550bbdc15d228136196e09e766ff8bfdd07c7605225e` |

Full file hashes and parity audit metadata live in [`datasets/manifest_barnbench_cy.json`](datasets/manifest_barnbench_cy.json).
*(An optional Phase-2 Hard Tier archive of 111 long-context MIT items from `hard.jsonl` is stored separately in `translation_pack/phase2_hard_tier/`.)*

---

## Baseline Leaderboard: `EryriLabs-Dewis-0.6B` (`stage3_promoted`)

Evaluated locally in GPU Docker via [`serve_dewis_systemone.py`](serve_dewis_systemone.py) + unmodified `python -m jevbench.cli run --adapter typesafe` (full public export in [`results/v1.0/dewis_0.6b_scorecard.json`](results/v1.0/dewis_0.6b_scorecard.json)):

### Headline Scorecard (360/360 Decisions, 0 Failures, 100.0% Strict Schema Validity)

| Evaluation Split | Accuracy | Strict Valid | Brier | 10-bin ECE | Ord MAE | Paraphrase Agr. | Median HTTP Latency |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Track A — Easy CY (`easy_cy.jsonl`, 48)** | **97.92%** (47/48) | **100.0%** | **0.0818** | 0.1714 | — | — | 104.1 ms |
| **Track A — Standard CY (`original_cy.jsonl`, 72)** | **55.56%** (40/72) | **100.0%** | 0.6120 | 0.1963 | 0.6596 | 50.0% (33.3% both) | 103.5 ms |
| **Track A — Pooled Core CY (120)** | **72.50%** (87/120) | **100.0%** | 0.3999 | **0.0919** | 0.6596 | 50.0% (33.3% both) | 103.7 ms |
| **Track B — Easy CY / EN Schema (48)** | **85.42%** (41/48) | **100.0%** | 0.2196 | **0.0880** | — | — | 50.3 ms |
| **Track B — Pooled Core CY / EN Schema (120)** | **64.17%** (77/120) | **100.0%** | 0.5193 | 0.1420 | 0.4928 | 58.3% (33.3% both) | 50.3 ms |
| **Upstream English JevBench — Easy EN (48)** | **95.83%** (46/48) | **100.0%** | 0.0848 | 0.1516 | — | — | 51.0 ms |
| **Upstream English JevBench — Standard EN (72)** | **75.00%** (54/72) | **100.0%** | 0.4038 | 0.1812 | 0.3215 | 66.7% (58.3% both) | 51.0 ms |
| **Upstream English JevBench — Pooled EN (120)** | **83.33%** (100/120) | **100.0%** | **0.2762** | **0.0538** | **0.3215** | 66.7% (58.3% both) | 51.0 ms |

### Per-Family Breakdown (`EryriLabs-Dewis-0.6B`, Pooled 120 Decisions)

| Family | Track A — Full CY Acc (Brier) | Track B — CY / EN Schema Acc (Brier) | Upstream EN Baseline Acc (Brier) |
|---|---:|---:|---:|
| **`tool_selection`** (12) | **100.0%** (0.0251) | **100.0%** (0.0251) | **100.0%** (0.0227) |
| **`fact`** (12) | **100.0%** (0.0845) | 75.0% (0.3813) | 91.7% (0.1144) |
| **`extraction`** (24) | **83.3%** (0.2940) | 66.7% (0.5184) | 87.5% (0.1893) |
| **`intent`** (24) | **79.2%** (0.3101) | 66.7% (0.4403) | 83.3% (0.2904) |
| **`ordinal`** (12) | 58.3% (0.4656) | **83.3%** (0.2966) | 83.3% (0.2699) |
| **`policy`** (12) | 58.3% (0.5585) | 50.0% (0.7838) | 83.3% (0.2953) |
| **`routing`** (12) | 58.3% (0.5050) | 50.0% (0.5779) | 91.7% (0.2429) |
| **`adequacy`** (12) | 25.0% (1.1524) | 16.7% (1.2105) | 41.7% (0.8569) |

---

## Reproducing in Docker

### Run `EryriLabs-Dewis-0.6B` on `BarnBench-CY`
```bash
docker run --rm --gpus all \
  -v "${PWD}:/barnbench" \
  -v "/path/to/eryrilabs-dewis-eval:/dewis:ro" \
  -v "${HOME}/.cache/huggingface:/data_store/hf_cache" \
  eryrilabs-dewis-stage2:latest \
  python /barnbench/run_barnbench_eval.py
```

### Rebuild Datasets from `translation_pack/`
```bash
python build_and_audit_datasets.py
```

### Evaluate Any TypeSafe `/v1/systemone` or OpenAI-Compatible Endpoint
```bash
docker build -t barnbench-cy .
docker run --rm -v "${PWD}/datasets:/app/datasets" barnbench-cy \
  python -m jevbench.cli run \
  --tasks /app/datasets/public/original_cy.jsonl \
  --adapter typesafe --endpoint https://your-endpoint.example \
  --key-env YOUR_API_KEY --model your-model \
  --results /tmp/run/results.jsonl --raw-dir /tmp/run/raw --ledger /tmp/run/ledger.jsonl
```

---

## Credits, Attribution & License

`BarnBench-CY` would not exist without the open-source work of the upstream authors below:

- **Florian Standhartinger & Contributors — [JevBench](https://github.com/fstandhartinger/jevbench) ([Benchmark Heaven Leaderboard](https://benchmarkheaven.com/jev-models)):** Original creator and authors of the JevBench benchmark methodology, the unmodified Python evaluation harness (`upstream_jevbench/jevbench/`), the calibration/paraphrase scoring framework, and the original public MIT-licensed English decision tasks (`original.jsonl`, `easy.jsonl`, `hard.jsonl`) from which the Welsh tasks in `BarnBench-CY` are adapted. Copyright (c) 2026 Florian Standhartinger and contributors (MIT License). See [`upstream_jevbench/LICENSE`](upstream_jevbench/LICENSE) and [`upstream_jevbench/THIRD-PARTY.md`](upstream_jevbench/THIRD-PARTY.md).
- **TypeSafe AI — [Jev / `/v1/systemone` API](https://docs.typesafe.ai/api):** Originators of the public typed-decision request/response wire format (`state`, `questions`, and the `noul` / `choice` / `score` primitives).
- **EryriLabs ([Dwain Barnes](https://github.com/dwain-barnes)):** Welsh (*Cymraeg*) linguistic and cultural adaptation of the public MIT tasks (Track A Full Cymraeg and Track B Bilingual CY-state / EN-schema), SHA-256 parity auditing scripts, and Welsh model baseline evaluations.

*`BarnBench-CY` is an independent open-source Welsh adaptation released under the **MIT License** (see [`LICENSE`](LICENSE)) and is not affiliated with or endorsed by Benchmark Heaven or TypeSafe AI.*
