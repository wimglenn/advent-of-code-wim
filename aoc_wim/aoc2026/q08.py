"""
--- Day 8: Word Pass ---
https://adventofcode.com/2026/day/8
"""
import math
from aocd import data

seed, start, length = data.splitlines()
s0 = seed.split()[-1]
w = int(length.split()[-1])
i0 = int(start.split()[-1]) - 1

s = s0
for i in range(200):
    s += s[i:2*i + 1][::-1]
print("answer_a:", s[i0:i0+w])

i0 += 100_000_000_000_000
for _ in range(2):
    i = math.isqrt(8 * (i0 - len(s0)) + 1) // 2  # triangle square root
    left = len(s0) + i * (i + 1)//2  # triangle number
    i0 = 2*i + 1 - i0 + left - w
b = s[i0:i0+w]
print("answer_b:", b)
