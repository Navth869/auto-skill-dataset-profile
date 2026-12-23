# auto-skill-dataset-profile

Offline, zero-dependency reusable agent skill (`SKILL.md` package) that profiles local CSV, TSV, and JSONL datasets before modeling or reasoning—returning exact row/column counts, SHA-256 fingerprint, missingness, duplicate rows/keys, constant/ID-like flags, and ML target-leakage screening heuristics.

## Install

Copy this folder into your agent's skills directory (for example `.agents/skills/dataset-profile/` or `~/.gemini/config/skills/dataset-profile/`). Requires Python 3.12 stdlib only.

## Usage

```bash
python3 scripts/profile_dataset.py examples/sample.csv --key user_id --target label
python3 scripts/profile_dataset.py path/to/data.jsonl --target y --format json
```

See [references/options_and_heuristics.md](references/options_and_heuristics.md) for all flags and heuristics.

## Token Footprint

- Entry file (`SKILL.md`): **256 tokens** (69 body words), limit 500 tokens / 150 words.
- Typical benchmark run (with skill): **1,641.22 ± 309.99 tokens** vs **2,762.50 ± 474.32 tokens** verbatim `no_skill` (**-40.6%**) and **-42.9%** runtime.
- Compact stdout only: **188–237 tokens** (**84.2%–96.8%** reduction vs raw dataset files including `SKILL.md`).

See [RESULTS.md](RESULTS.md) for full verification tables and negative/injection checks.

## Safety & Limitations

- Read-only, zero network calls, zero subprocesses, zero file writes.
- Truncates column names/values to 60 chars, strips control chars, frames output with `[UNTRUSTED_DATA_SAMPLE]`, and flags prompt-override phrases (`injection_patterns_flagged`).
- Linear Pearson correlation (`|r| >= 0.90`) and categorical purity (`>= 95%`, cardinality 2–20) are fast screening heuristics and will miss subtle non-linear or multi-column leakage.
- Does not support binary Excel (`.xlsx`) or Parquet files.
- Cost: **$0** (Python stdlib only). License: [MIT](LICENSE).
