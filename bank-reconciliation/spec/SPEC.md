# Reconcile a bank statement against the ledger and list unmatched items

## Goal

Reconcile a bank statement against the ledger and list unmatched items.

## Steps

1. Export the bank statement and the ledger cash account for the same period as CSV.
2. Run `python3 code/reconcile.py bank.csv ledger.csv --days 3`.
3. Book unmatched bank items (fees, interest) in the ledger; list unmatched ledger items as outstanding (uncleared cheques, deposits in transit).
4. Check: ledger balance + unmatched bank items = bank balance + outstanding ledger items.

## Edge cases

- Split payments (one bank line paying two invoices) need manual matching or grouping.
- Same amount twice in the window: the closest date wins; review those pairs.
- Currency and sign conventions must match (bank debits negative).

## Don'ts

- Don't force-match by changing amounts; investigate the difference.
- Don't reconcile across periods without carrying forward outstanding items.

## Routes (free first)

1. `python-stdlib`: `code/reconcile.py` (no install).
