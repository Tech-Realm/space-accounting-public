# Build an accounts-receivable aging report (current, 1-30, 31-60, 61-90, 90+ days) from open invoices

## Goal

Build an accounts-receivable aging report (current, 1-30, 31-60, 61-90, 90+ days) from open invoices.

## Steps

1. Export open (unpaid) invoices with due dates.
2. Run `python3 code/aging.py invoices.csv --asof <period end>`.
3. Chase 31+ day buckets; consider a provision for 90+.

## Edge cases

- Partial payments: use the open balance, not the invoice total.
- Credit notes are negative amounts in the bucket of their due date.

## Don'ts

- Don't age by invoice date when terms differ per customer; use due date.

## Routes (free first)

1. `python-stdlib`: `code/aging.py` (no install).
