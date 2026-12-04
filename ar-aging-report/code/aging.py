#!/usr/bin/env python3
"""AR aging. usage: aging.py invoices.csv --asof YYYY-MM-DD"""
import argparse, csv, collections, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--asof", required=True); a = ap.parse_args()
asof = dt.date.fromisoformat(a.asof); B = ["current", "1-30", "31-60", "61-90", "90+"]
tot = collections.OrderedDict((b, 0.0) for b in B); per = collections.defaultdict(lambda: collections.OrderedDict((b, 0.0) for b in B))
for r in csv.DictReader(open(a.csv)):
    late = (asof - dt.date.fromisoformat(r["due_date"])).days; amt = float(r["amount"])
    b = B[0] if late <= 0 else B[1] if late <= 30 else B[2] if late <= 60 else B[3] if late <= 90 else B[4]
    tot[b] += amt; per[r["customer"]][b] += amt
print("%-12s" % "customer" + "".join("%10s" % b for b in B))
for c, v in sorted(per.items()): print("%-12s" % c + "".join("%10.2f" % x for x in v.values()))
print("TOTAL " + " ".join("%s=%.2f" % kv for kv in tot.items()) + " sum=%.2f" % sum(tot.values()))
