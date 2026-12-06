"""
--- Day 6: Chronal Coordinates ---
https://adventofcode.com/2018/day/6
"""
from io import StringIO

import numpy as np
from aocd import data
from aocd import extra


vs = np.loadtxt(StringIO(data), dtype=int, delimiter=",")
w, h = vs.max(axis=0) + 1
n = len(vs)
max_sum = extra.get("max_sum", 10_000)
ps = np.mgrid[:w, :h].transpose(1, 2, 0).reshape(-1, 1, 2)
ds = np.abs(ps - vs).sum(axis=2)
d = ds.argmin(axis=1)
ties = d != n - 1 - np.fliplr(ds).argmin(axis=1)
d[ties] = -1
border = {*d[:w], *d[-w:], *d[::h], *d[::-h]}
areas = [(d == c).sum() for c in range(n) if c not in border]
print("answer_a:", max(areas))
print("answer_b:", (ds.sum(axis=1) < max_sum).sum())
