# Produce a straight-line or double-declining depreciation schedule that ends at salvage value

## Goal

Produce a straight-line or double-declining depreciation schedule that ends at salvage value.

## Steps

1. Get cost, salvage and useful life from the asset register.
2. Run the script with the method your policy uses.
3. Book each year's depreciation: Dr Depreciation expense / Cr Accumulated depreciation.

## Edge cases

- Part-year first years need pro-rating (months in service / 12).
- Tax depreciation rules differ from book rules per country.

## Don'ts

- Don't depreciate land.
- Don't let book value go below salvage.

## Routes (free first)

1. `python-stdlib`: `code/depreciation.py` (no install).
