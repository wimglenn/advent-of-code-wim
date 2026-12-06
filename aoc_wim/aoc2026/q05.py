"""
--- Day 5: Rhythmic Factory ---
https://adventofcode.com/2026/day/5
"""
from aocd import data
from functools import partial


def append(value, A):
    return value * 10 + A

def multiply(value, A):
    return value * A

def divide(value, A):
    return value // A

def replace(value, A, B):
    return int(str(value).replace(A, B))

def octal(value):
    return int(f"{value:o}")

def bksp(value):
    return value // 10


funcs = []
for button in data.replace("[", "").replace("]", "").split():
    if button.isdigit():
        funcs.append(partial(append, A=int(button)))
    if button.startswith("*"):
        funcs.append(partial(multiply, A=int(button[1:])))
    if button.startswith("/"):
        funcs.append(partial(divide, A=int(button[1:])))
    if "->" in button:
        A, B = button.split("->")
        funcs.append(partial(replace, A=A, B=B))
    if button == "bksp":
        funcs.append(bksp)
    if button == "oct":
        funcs.append(octal)


vals = {0}
for _ in range(3):
    vals.update({f(v) for f in funcs for v in vals})
print("answer_a:", sum(vals))


new_vals = vals
while new_vals:
    fv = {f(v) for f in funcs for v in vals}
    new_vals = {v for v in fv if v <= 9999} - vals
    vals.update(new_vals)
print("answer_b:", sum(vals))
