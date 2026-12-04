#!/usr/bin/env python3
"""Categorise bank transactions with keyword rules and emit journal + trial balance. usage: book.py tx.csv rules.csv [--bank Bank]"""
import argparse, csv, collections
ap = argparse.ArgumentParser(); ap.add_argument("tx"); ap.add_argument("rules"); ap.add_argument("--bank", default="Bank")
ap.add_argument("--suspense", default="Suspense"); a = ap.parse_args()
rules = [(r["pattern"].lower(), r["account"]) for r in csv.DictReader(open(a.rules))]
tb = collections.defaultdict(float); journal = []
for t in csv.DictReader(open(a.tx)):
    amt = round(float(t["amount"]), 2); acct = next((ac for p, ac in rules if p in t["description"].lower()), a.suspense)
    # money in: Dr Bank / Cr acct ; money out: Dr acct / Cr Bank
    dr, cr = (a.bank, acct) if amt > 0 else (acct, a.bank)
    journal.append((t["date"], dr, cr, abs(amt), t["description"]))
    tb[dr] += abs(amt); tb[cr] -= abs(amt)
for j in journal: print("%s  Dr %-14s Cr %-14s %10.2f  %s" % j)
deb = sum(v for v in tb.values() if v > 0); cre = -sum(v for v in tb.values() if v < 0)
print("TRIAL BALANCE")
for k in sorted(tb): print("  %-16s %10.2f" % (k, tb[k]))
print("debits %.2f credits %.2f %s" % (deb, cre, "BALANCED" if abs(deb - cre) < 0.005 else "OUT OF BALANCE"))
print("suspense_lines %d" % sum(1 for j in journal if a.suspense in (j[1], j[2])))
