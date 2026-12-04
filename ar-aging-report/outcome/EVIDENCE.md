# Evidence: ar-aging-report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check ar-aging-report`.

## Checks

```yaml
checks:
  - name: aging-fixture
    run: "python3 code/aging.py outcome/fixtures/inv.csv --asof 2026-12-01"
    expect_regex: "current=500\\.00 1-30=300\\.00 31-60=700\\.00 61-90=120\\.00 90\\+=250\\.00 sum=1870\\.00"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:10:34 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:55:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:55:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:55:55 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:07:45 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |

## Inputs (fixtures)

- `outcome/fixtures/inv.csv`

