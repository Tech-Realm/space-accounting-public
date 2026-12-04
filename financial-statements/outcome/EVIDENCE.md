# Evidence: financial-statements

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check financial-statements`.

## Checks

```yaml
checks:
  - name: statements-fixture
    run: "python3 code/statements.py outcome/fixtures/tb.csv"
    expect_regex: "net_income 4100\\.00[\\s\\S]*assets 10000\\.00 liabilities 2900\\.00 equity 7100\\.00\\nidentity OK"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:06 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:10:35 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:47 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |

## Inputs (fixtures)

- `outcome/fixtures/tb.csv`

