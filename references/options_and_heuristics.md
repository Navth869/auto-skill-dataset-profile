# Options and Heuristics

## CLI Usage

```bash
python3 scripts/profile_dataset.py data.csv [--target label] [--key id] [--format compact|json]
```

## Options

| Flag | Default | Description |
|---|---|---|
| `path` | — | Path to `.csv`, `.tsv`, or `.jsonl` / `.ndjson` file. |
| `--delimiter` | auto | Override CSV/TSV delimiter (single char or `\t`). |
| `--target` | none | Target column name to screen for high-risk leakage signals. |
| `--key` | none | Key column name(s) (comma-separated) for duplicate-key counting. |
| `--format` | `compact` | `compact` text summary or `json`. |
| `--max-cols` | `40` | Max columns emitted in detail (1–200). |
| `--max-rows` | `200000` | Stop scanning after this many rows and set `truncated=true`. |
| `--max-bytes` | `52428800` | Reject files larger than this byte limit (default 50 MB). |

## Heuristics

- **Missing tokens**: `""`, `na`, `n/a`, `null`, `none`, `nan`, `?` (case-insensitive).
- **Inferred types**: `empty`, `bool`, `int`, `float`, `date`, `string`, `mixed`.
- **Flags**:
  - `constant`: <= 1 distinct non-missing value.
  - `all_unique_id`: distinct count equals non-missing rows (with >= 10 rows) for string/int columns.
  - `high_missing`: >= 20% missing values.
  - `leakage_suspect` (when `--target` is set): exact equality/negation with target, |Pearson r| >= 0.90 for numeric pairs, or >= 95% purity (categorical column where each non-missing value maps to one target class, cardinality <= 20, non-missing >= 20).

## Safety

- Read-only, zero network calls, zero file writes.
- Truncates column names/values to 60 chars, strips control chars, frames output with `[UNTRUSTED_DATA_SAMPLE]`, and sets `injection_patterns_flagged` when prompt-override phrases appear.
