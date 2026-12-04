"""
--- Day 4: Perilous Pier ---
https://adventofcode.com/2026/day/4
"""
from aocd import data


def periodic(line, n):
    for i in range(n):
        s = set(line[i::n])
        s.discard("?")
        if len(s) > 1:
            return False
    return True


def instructions(line):
    for n in range(1, len(line)):
        if periodic(line, n):
            return n
    return len(line)


print("answer_a:", sum(instructions(x) for x in data.split()))
print("answer_b:", instructions(data.replace("\n", "")))
