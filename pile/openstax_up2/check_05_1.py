"""Replay checker for 05.1 Electric Charge episodes. Exact arithmetic where the inputs are exact.
Run: python3 check_05_1.py   (prints each episode's recomputed answer; exits non-zero on mismatch)"""
from fractions import Fraction as F
import sys

E = F(1602176634, 10**28)          # coulombs per elementary charge, exact in SI since 2019
M_E = 9.1093837e-31                # kg, electron mass: MEASURED constant, not in the base (flagged)

def sig(x, n):                     # round to n significant figures, as float
    from math import log10, floor
    x = float(x); return round(x, n - 1 - floor(log10(abs(x))))

EPISODES = [
  # id, description, computed value, stated answer, sig figs
  ("5.1-E1", "count for -2.00e-9 C",              F(-2, 10**9) / E,                 -1.25e10, 3),
  ("5.1-E2", "count for +0.500e-6 C",             F(5, 10**7) / E,                   3.12e12, 3),
  ("5.1-E3", "coulombs for 1.80e20 electrons",    -F(18, 10) * 10**20 * E,          -28.8,    3),
  ("5.1-E4", "coulombs for 3.75e21 electrons",    -F(375, 100) * 10**21 * E,        -601.0,   3),
  ("5.1-E5", "count magnitude for 40.0 C",        F(40) / E,                         2.50e20, 3),
  ("5.1-E6", "closed boundary: +5e10 and -2e10 touch, total count", F(5*10**10 - 2*10**10), 3e10, 1),
  ("5.1-E7", "amber gains 4e9 electrons; cloth's net count",        F(4*10**9),      4e9,     1),
  ("5.1-E8", "count leaves boundary at 2.0e15 per s for 3.0 s; change inside", F(-2*10**15*3), -6.0e15, 2),
  ("5.1-X1", "[needs electron mass] mass added by 1.25e10 electrons, kg", float(F(2,10**9)/E) * M_E, 1.14e-20, 3),
]
bad = 0
for eid, desc, val, stated, n in EPISODES:
    got = sig(val, n); ok = abs(got - stated) <= abs(stated) * 1e-9
    bad += not ok
    print(f"{eid:8s} {'ok ' if ok else 'BAD'} {got:<12.4g} stated {stated:<12.4g} {desc}")
print("one coulomb =", sig(1 / E, 10), "elementary charges")
sys.exit(bad)
