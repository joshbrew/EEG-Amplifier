"""Ideal DC stress and small-signal loading examples for P2. No safety limits.
Usage: python reference.py --modules 16 --volts 5.5 --source-ohms 10000
Uses the Python standard library. No hardware I/O.
"""
import argparse
import math

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--modules", type=int, default=16)
parser.add_argument("--volts", type=float, default=5.5)
parser.add_argument("--source-ohms", type=float, default=10000)
args = parser.parse_args()
if args.modules < 1 or not all(math.isfinite(v) and v >= 0 for v in (args.volts, args.source_ohms)):
    parser.error("Supply a positive module count and finite nonnegative voltage and impedance.")
# Illustrative stress across each complete resistor string in the same direction.
# 1% low resistance is a sensitivity case, not an end-of-life guarantee.
one = 1e6 * 0.99
branch_uA = 1e6 * args.volts / (2 * one)
print("Illustrative static stress. No human connection or compliance inference.")
print("N   Load_Mohm   Intact_uA   One_short_uA   Imbalance_dB")
for n in sorted({1, 2, 4, 8, 16, args.modules}):
    # Equal ideal midpoints. Each sense source drives a single branch.
    # One shared reference source drives n parallel branches in this example.
    sense = 10e6 / (12e6 + args.source_ohms)
    ref = 10e6 / (12e6 + n * args.source_ohms)
    delta = abs(sense - ref)
    rejection = math.inf if not delta else 20 * math.log10((sense + ref) / (2 * delta))
    print(f"{n:2}  {12/n:10.3f}   {n*branch_uA:9.3f}   {(n+1)*branch_uA:12.3f}   {rejection:12.2f}")

