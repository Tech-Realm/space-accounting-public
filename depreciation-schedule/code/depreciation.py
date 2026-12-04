#!/usr/bin/env python3
"""usage: depreciation.py --cost 10000 --salvage 1000 --life 5 [--method sl|ddb]"""
import argparse
ap = argparse.ArgumentParser(); ap.add_argument("--cost", type=float, required=True); ap.add_argument("--salvage", type=float, default=0)
ap.add_argument("--life", type=int, required=True); ap.add_argument("--method", choices=["sl", "ddb"], default="sl"); a = ap.parse_args()
bv = a.cost
for y in range(1, a.life + 1):
    if a.method == "sl":
        dep = (a.cost - a.salvage) / a.life
    else:
        dep = bv * 2 / a.life
        if y == a.life or bv - dep < a.salvage:
            dep = bv - a.salvage
    bv -= dep
    print("year %d depreciation %.2f book_value %.2f" % (y, dep, bv))
print("final_book_value %.2f" % bv)
