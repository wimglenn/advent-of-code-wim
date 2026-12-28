"""
--- Day 23: Experimental Emergency Teleportation ---
https://adventofcode.com/2018/day/23
"""
from itertools import product

import pulp
from aocd import data
from parse import parse

template = "pos=<{:d},{:d},{:d}>, r={:d}"
bots = [parse(template, s).fixed for s in data.splitlines()]

# the optimum must lie inside some bot's range, so this box contains it
lo = [min(b[k] - b[3] for b in bots) for k in range(3)]
hi = [max(b[k] + b[3] for b in bots) for k in range(3)]

prob = pulp.LpProblem("problem", pulp.LpMinimize)
cs = [prob.add_variable(f"c{i}", lowBound=0, upBound=1, cat="Integer") for i in range(len(bots))]
x, y, z = (
    prob.add_variable(name, lowBound=lo[k], upBound=hi[k], cat="Integer")
    for k, name in enumerate("xyz")
)
n = prob.add_variable("n")

prob += -n
prob += n == sum(cs)
for i, (*p, r) in enumerate(bots):
    for s in product([-1, 1], repeat=3):
        d = sum(sk * (v - pk) for sk, v, pk in zip(s, (x, y, z), p))
        # largest value d can take inside the box -> tightest valid big-M
        dmax = sum(max(sk * (lo[k] - p[k]), sk * (hi[k] - p[k])) for k, sk in enumerate(s))
        M = max(dmax - r, 0)
        prob += d <= r + (1 - cs[i]) * M

stats = prob.solve()
assert stats.status == pulp.constants.LpSolveStatus.Optimal, stats.status_str

v = [round(pulp.value(c)) for c in (x, y, z)]
n_ok = sum(sum(abs(a - b) for a, b in zip(v, p)) <= r for *p, r in bots)
assert n_ok == round(pulp.value(n)), (n_ok, pulp.value(n))  # catches big-M cheating
print("best location:", v)
print("bots in range:", n_ok)
print("distance from origin:", sum(abs(c) for c in v))
