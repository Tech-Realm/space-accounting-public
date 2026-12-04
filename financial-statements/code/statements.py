#!/usr/bin/env python3
"""Income statement + balance sheet from a trial balance (debit-positive balances). usage: statements.py tb.csv"""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
g = lambda t: [(r["account"], float(r["balance"])) for r in rows if r["type"] == t]
inc = -sum(v for _, v in g("income")); exp = sum(v for _, v in g("expense")); ni = inc - exp
assets = sum(v for _, v in g("asset")); liab = -sum(v for _, v in g("liability")); eq = -sum(v for _, v in g("equity")) + ni
print("INCOME STATEMENT"); [print("  %-18s %10.2f" % (a, -v)) for a, v in g("income")]; [print("  %-18s %10.2f" % (a, -v)) for a, v in g("expense")]
print("net_income %.2f" % ni)
print("BALANCE SHEET"); print("assets %.2f liabilities %.2f equity %.2f" % (assets, liab, eq))
print("identity %s" % ("OK" if abs(assets - liab - eq) < 0.005 else "BROKEN"))
