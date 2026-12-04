"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
"""
from aocd import data
from aoc_wim.zgrid import ZGrid


grid = ZGrid(data)
zs = grid.z("#", first=False)
seen = set()
set_zs = set(zs)
a = b = 0
for i, z0 in enumerate(zs):
    for z1 in zs[i+1:]:
        if z1.real >= z0.real:
            dz1 = z1 - z0
            z2 = z1 + dz1 * 1j
            z3 = z2 - dz1
            sq = frozenset([z0, z1, z2, z3])
            if sq not in seen and sq <= set_zs:
                seen.add(sq)
                a += dz1.imag == 0
                b += 1

print("answer_a:", a)
print("answer_b:", b)
