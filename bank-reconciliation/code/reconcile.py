#!/usr/bin/env python3
"""Match bank lines to ledger lines by exact amount within +/- N days. usage: reconcile.py bank.csv ledger.csv [--days 3]"""
import argparse, csv, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("bank"); ap.add_argument("ledger"); ap.add_argument("--days", type=int, default=3)
a = ap.parse_args()
d = lambda s: dt.date.fromisoformat(s.strip())
bank = [dict(r, amount=round(float(r["amount"]), 2), date=d(r["date"])) for r in csv.DictReader(open(a.bank))]
led = [dict(r, amount=round(float(r["amount"]), 2), date=d(r["date"]), used=False) for r in csv.DictReader(open(a.ledger))]
matched, ub = [], []
for b in sorted(bank, key=lambda r: r["date"]):
    c = [l for l in led if not l["used"] and l["amount"] == b["amount"] and abs((l["date"] - b["date"]).days) <= a.days]
    if c:
        best = min(c, key=lambda l: abs((l["date"] - b["date"]).days)); best["used"] = True; matched.append((b, best))
    else:
        ub.append(b)
ul = [l for l in led if not l["used"]]
print("matched %d" % len(matched))
print("unmatched_bank %d %.2f" % (len(ub), sum(r["amount"] for r in ub)))
print("unmatched_ledger %d %.2f" % (len(ul), sum(r["amount"] for r in ul)))
for r in ub: print("  BANK  ", r["date"], r["amount"], r.get("description", ""))
for r in ul: print("  LEDGER", r["date"], r["amount"], r.get("ref", ""))
