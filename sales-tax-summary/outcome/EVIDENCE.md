# Evidence: sales-tax-summary

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check sales-tax-summary`.

## Checks

```yaml
checks:
  - name: taxsum-fixture
    run: "python3 code/taxsum.py outcome/fixtures/lines.csv"
    expect_regex: "rate 17% net 1500\\.00 tax 255\\.00[\\s\\S]*total net 2000\\.00 tax 270\\.00 gross 2270\\.00"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:07 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T10:10:35 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:55:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:49 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |

## Inputs (fixtures)

- `outcome/fixtures/lines.csv`

