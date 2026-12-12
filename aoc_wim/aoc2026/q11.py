"""
--- Day 11: Sprawling Warehouse ---
https://adventofcode.com/2026/day/11
"""
from operator import lt, gt, le, ge
from aocd import data


a = 2026
lines = data.splitlines()
for line in lines:
    if " if " in line:
        line, cond = line.split(" if ")
        _, op, y = cond.split()
        if op == "<" and a >= int(y):
            continue
        elif op == ">" and a <= int(y):
            continue
    if line.startswith("acc = acc +"):
        a += int(line.split()[-1])
    else:
        a = int(line.split()[2]) - a
print("answer_a:", a)


def merge_overlap(ranges):
    ranges = sorted(ranges)
    result = []
    while ranges:
        x1, y1 = ranges.pop()
        while ranges and ranges[-1][-1] + 1 >= x1:
            x0, _y0 = ranges.pop()
            x1 = min(x0, x1)
        result.append((x1, y1))
    return result


acc = [(2026, 2026)]
while lines:
    line = lines.pop()
    if " if " in line:
        action, cond = line.split(" if ")
        _, inequality, y = cond.split()
        op = lt if inequality == "<" else gt
        y = int(y)
        acc_new = []
        for x0, x1 in acc:
            if not op(x0, y) and not op(x1, y):
                acc_new.append((x0, x1))
            elif not op(x0, y):
                acc_new.append((x0, y))
            elif not op(x1, y):
                acc_new.append((y, x1))
            if action.startswith("acc = acc +"):
                d = int(action.split()[-1])
                x0 -= d
                x1 -= d
                if op(x0, y) and op(x1, y):
                    acc_new.append((x0, x1))
                elif op(x0, y):
                    y += 1 if op is gt else -1
                    acc_new.append((x0, y))
                elif op(x1, y):
                    y += 1 if op is gt else -1
                    acc_new.append((y, x1))
            else:
                d = int(action.split()[2])
                x0 = d - x0
                x1 = d - x1
                if op(x0, y) and op(x1, y):
                    acc_new.append((x1, x0))
                elif op(x0, y):
                    y += 1 if op is gt else -1
                    acc_new.append((x0, y))
                elif op(x1, y):
                    y += 1 if op is gt else -1
                    acc_new.append((y, x1))
        acc = merge_overlap(acc_new)
    elif line.startswith("acc = acc +"):
        d = int(line.split()[-1])
        acc = [(x0 - d, x1 - d) for x0, x1 in acc]
    else:
        d = int(line.split()[2])
        acc = [(d - x1, d - x0) for x0, x1 in acc]


b = sum(y - x + 1 for x, y in acc)
print("answer_b:", b)
