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


vals0 = {0}
vals1 = set()
vals2 = set()
vals3 = set()
for f in funcs:
    vals1.add(f(0))
for val in vals1:
    for f in funcs:
        vals2.add(f(val))
for val in vals2:
    for f in funcs:
        vals3.add(f(val))
vals = vals0 | vals1 | vals2 | vals3
print("answer_a:", sum(vals))


while True:
    new_vals = set()
    for v0 in vals:
        for f in funcs:
            v1 = f(v0)
            if v1 not in vals and v1 <= 9999:
                new_vals.add(v1)
    if not new_vals:
        break
    vals.update(new_vals)
print("answer_b:", sum(vals))
