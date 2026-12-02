"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
"""
from aocd import data
from collections import Counter
from collections import deque


s = "roygbv"
d = deque(s)
dist = {}  # precompute all distances
for c in s:
    d.rotate(-1)
    dist[c] = {a: n for a, n in zip(reversed(d), range(6, 0, -1))}

result = sum(dist[x][y] for x, y in zip("r" + data, data))
print("answer_a:", result)

c = Counter(data)
data_b = "".join(k * c.pop(k, 0) for k in dist["r"])
result = sum(dist[x][y] for x, y in zip("r" + data_b, data_b))
print("answer_b:", result)
