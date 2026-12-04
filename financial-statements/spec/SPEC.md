# Produce an income statement and balance sheet from a trial balance and prove assets = liabilities + equity

## Goal

Produce an income statement and balance sheet from a trial balance and prove assets = liabilities + equity.

## Steps

1. Export the closing trial balance with an account type column.
2. Run `python3 code/statements.py tb.csv`.
3. If identity is BROKEN, the trial balance is out of balance or an account type is wrong.

## Edge cases

- Contra accounts (accumulated depreciation) carry the opposite sign of their group.
- Dividends/drawings reduce equity, not income.

## Don'ts

- Don't present statements whose identity check fails.

## Routes (free first)

1. `python-stdlib`: `code/statements.py` (no install).
