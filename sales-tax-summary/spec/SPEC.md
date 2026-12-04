# Summarise output tax by rate from invoice lines for a sales-tax/VAT return

## Goal

Summarise output tax by rate from invoice lines for a sales-tax/VAT return.

## Steps

1. Export invoice lines with net amount and tax rate.
2. Run the script.
3. Copy the per-rate figures into the return; keep the output as working papers.

## Edge cases

- Rounding: per line vs per invoice can differ by cents; follow your tax authority's rule.
- Exempt vs zero-rated are different boxes even at 0%.

## Don'ts

- Don't file without reconciling to the ledger tax accounts.

## Routes (free first)

1. `python-stdlib`: `code/taxsum.py` (no install).
