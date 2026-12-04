#!/usr/bin/env python3
"""usage: taxsum.py lines.csv"""
import csv, sys, collections
net = collections.defaultdict(float); tax = collections.defaultdict(float)
for r in csv.DictReader(open(sys.argv[1])):
    n = float(r["net"]); rt = float(r["rate"]); net[rt] += n; tax[rt] += round(n * rt / 100, 2)
for rt in sorted(net): print("rate %g%% net %.2f tax %.2f" % (rt, net[rt], tax[rt]))
print("total net %.2f tax %.2f gross %.2f" % (sum(net.values()), sum(tax.values()), sum(net.values()) + sum(tax.values())))
