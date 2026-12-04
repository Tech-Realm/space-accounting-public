# Turn a bank transactions CSV into balanced double-entry journal lines and a trial balance

## Goal

Turn a bank transactions CSV into balanced double-entry journal lines and a trial balance.

## Steps

1. Write keyword rules mapping descriptions to accounts (rules.csv).
2. Run `python3 code/book.py tx.csv rules.csv`.
3. Review every Suspense line and add a rule or book it manually.
4. Confirm the trial balance says BALANCED, then import the journal into your accounting tool.

## Edge cases

- Refunds reverse the usual direction; rules match on text, not sign.
- Mixed-VAT receipts need splitting before booking.

## Don'ts

- Don't leave Suspense non-zero at period end.
- Don't edit bank amounts to make it balance.

## Routes (free first)

1. `python-stdlib`: `code/book.py` (no install).
