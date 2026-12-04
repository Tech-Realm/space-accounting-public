# Evidence: bookkeeping-from-csv

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bookkeeping-from-csv`.

## Checks

```yaml
checks:
  - name: books-balance
    run: "python3 code/book.py outcome/fixtures/tx.csv outcome/fixtures/rules.csv"
    expect_regex: "debits 2500\\.00 credits 2500\\.00 BALANCED"
  - name: suspense-flagged
    run: "python3 code/book.py outcome/fixtures/tx.csv outcome/fixtures/rules.csv"
    expect_regex: "suspense_lines 1"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:05 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:05 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T00:17:05 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T10:10:34 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T18:07:46 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:07:46 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.57 |

## Inputs (fixtures)

- `outcome/fixtures/rules.csv`
- `outcome/fixtures/tx.csv`

