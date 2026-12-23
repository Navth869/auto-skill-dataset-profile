# PLAN — `dataset-profile`

## File Layout
```text
auto-skill-dataset-profile/
├── SKILL.md                          # <=500 tokens, <=150 body words
├── scripts/
│   ├── profile_dataset.py            # Zero-dep CSV/TSV/JSONL profiler (stdlib)
│   └── check_token_budget.py         # Deterministic SKILL.md budget check
├── references/
│   └── options_and_heuristics.md     # CLI flags, missing/leakage heuristics, safety
├── examples/
│   └── sample.csv                    # Small demo dataset
├── tests/
│   └── test_profile_dataset.py       # Offline unit, negative, injection, budget tests
├── PLAN.md / REVIEW.md / RESULTS.md / README.md / LICENSE (MIT)
└── .github/{workflows/ci.yml, ISSUE_TEMPLATE/bug_report.md}
```

## Trigger Description
Use when inspecting a local CSV, TSV, or JSONL dataset (>30 rows) for schema, exact row/column counts, missingness, duplicate rows/keys, constant or ID-like columns, SHA-256 fingerprint, or ML target-leakage signals without reading raw rows into context. Do not use for tiny toy tables (<15 rows), binary Excel/Parquet files, or plotting charts.

## Inputs & Outputs
- **Inputs**: Local `.csv`/`.tsv`/`.jsonl`/`.ndjson` file, optional `--delimiter`, `--target`, `--key`, `--format compact|json`, `--max-cols` (1–200), `--max-rows`, `--max-bytes` (default 50 MB).
- **Outputs**: Compact summary or JSON with `sha256`, `rows`, `cols`, `duplicate_rows`, `duplicate_keys`, `leakage_suspects`, `injection_patterns_flagged`, and per-column inferred type, missing count/pct, distinct count, numeric min/max/mean, and flags.

## Acceptance Criteria & Cost
- `ruff check scripts tests` clean; `pytest -v` passes offline (`python3 -I`).
- `SKILL.md` <=500 tokens (actual: 256) and <=150 body words (actual: 69).
- Typical task <3,000 context tokens added; beats `no_skill` on steps and runtime (and raw payload reads by >85%).
- Hard cost limit: **$0** (zero external runtime deps, zero network calls).

## Phase 0 & 1 Summary
- **Existing tools surveyed (7)**: `Unknown-333/awesome-data-engineering-skills` (Other, 2026-12-22), `majid-alsakani/mizan-data-contract-lab` (MIT, 2026-12-12), `LarryKuhn/CSV-Profiler` (GPL-3.0, 2026-12-09), `cmotwere/skills` (MIT, 2026-12-07), `skerimoman-ship-it/csv-excel-auditor-claude-skill` (MIT, 2026-11-25), `shariful-haque-phd/smart-csv-profiler` (MIT, 2026-11-18), `KESHAV-26-2004/ai_insight_pipeline` (unlicensed, 2026-08-28).
- **Sourced needs**: User's own ML repos (`auto-ml-*`, `harbour-premium-lab`) require SHA-256 digests, missingness, duplicate keys, and leakage guards before modeling; raw dataset dumps cause arithmetic errors and token waste (LangChain Jul 2026; Medium Nov 2026).
- **Rejected candidates**: `excel-sheet-converter` (needs external deps; overlaps `anthropics/skills` xlsx), `csv-pretty-table` (plain prompt / `head` matches it).
