"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""
from collections import Counter
from aocd import data

c = Counter(map(int, data.split()))
a1, a2, a3, *_, b1, b2, b3 = c.most_common()
print("answer_a:", a1[0]*a2[0]*a3[0])
print("answer_b:", b1[0]*b2[0]*b3[0])
