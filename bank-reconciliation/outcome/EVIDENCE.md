# Evidence: bank-reconciliation

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bank-reconciliation`.

## Checks

```yaml
checks:
  - name: reconcile-fixture
    run: "python3 code/reconcile.py outcome/fixtures/bank.csv outcome/fixtures/ledger.csv"
    expect_regex: "matched 3\\nunmatched_bank 1 -15.50\\nunmatched_ledger 1 -300.00"
```

## Version 1.0.0: 12 of 12 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:05:59 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:09:41 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T10:10:34 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:55:55 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:55:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:55:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:07:46 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |

## Inputs (fixtures)

- `outcome/fixtures/bank.csv`
- `outcome/fixtures/ledger.csv`

