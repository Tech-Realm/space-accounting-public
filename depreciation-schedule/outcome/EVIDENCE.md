# Evidence: depreciation-schedule

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check depreciation-schedule`.

## Checks

```yaml
checks:
  - name: straight-line
    run: "python3 code/depreciation.py --cost 10000 --salvage 1000 --life 5"
    expect_regex: "year 1 depreciation 1800\\.00[\\s\\S]*final_book_value 1000\\.00"
  - name: double-declining
    run: "python3 code/depreciation.py --cost 10000 --salvage 1000 --life 5 --method ddb"
    expect_regex: "year 1 depreciation 4000\\.00[\\s\\S]*final_book_value 1000\\.00"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:05 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T00:17:06 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T00:17:06 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T10:10:34 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:55:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:07:47 | python-stdlib | default | darwin-a8f040c2 | PASS | 1.04 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.83 |
| 2026-12-04T18:07:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.55 |

