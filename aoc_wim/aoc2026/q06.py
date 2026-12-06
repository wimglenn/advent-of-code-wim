"""
--- Day 6: Obscured Airfield ---
https://adventofcode.com/2026/day/6
"""
import math
from collections import defaultdict
from collections import deque
from aocd import data
from aocd import extra


def shortest_path(graph, start, target):
    q = deque([(start,)])
    seen = set()
    while q:
        path0 = q.popleft()
        n0 = path0[-1]
        if n0 == target:
            return path0
        if n0 not in seen:
            seen.add(n0)
            for n1 in graph[n0]:
                q.append(path0 + (n1,))


graph = defaultdict(set)
for line in data.splitlines():
    left, *rights = map(int, line.replace("-", ",").split(","))
    for right in rights:
        graph[left].add(right)
        graph[right].add(left)

# corners
w = math.isqrt(len(graph))
c0, *cs = [x for x, vs in graph.items() if len(vs) == 2]
# find an edge by looking for another corner that is distance w away.
# two of them will be distance w and other, the diagonally opposite, will be at 2*w.
for c1 in cs:
    path = shortest_path(graph, c0, c1)
    if len(path) == w:
        break

# wlog, call c0-c1 the x-axis at y=0
# fill out the rest of the coords 0,0 to w-1,w-1
top = shortest_path(graph, c0, c1)
pos = {}
for x, node in zip(range(w), top):
    pos[node] = x, 0
while len(pos) < len(graph):
    update = {}
    for node in graph:
        if node not in pos:
            up = graph[node] & pos.keys()
            if up:
                [node_up] = up
                x, y = pos[node_up]
                update[node] = x, y + 1
    pos.update(update)

# the central node is the answer for part 1
[a] = [node for node, (x, y) in pos.items() if x == y == w//2]
print("answer_a:", a)

x1 = extra.get("x1", 47)
y1 = extra.get("y1", 30)
x2 = extra.get("x2", 29)
y2 = extra.get("y2", 59)
x3 = extra.get("x3", 56)
y3 = extra.get("y3", 35)
pk = extra.get("pk", 2026)

dx1 = x1 - pos[1][0]
dy1 = y1 - pos[1][1]
# translate everything so node 1 is at x1,y1
pos = {n: (x + dx1, y + dy1) for n, (x, y) in pos.items()}
assert pos[1] == (x1, y1)

x21 = x2 - x1
y21 = y2 - y1
px21 = pos[2][0] - x1
py21 = pos[2][1] - y1
if abs(x21) == abs(py21) and abs(y21) == abs(px21):
    # need to transpose/flip axes
    pos = {n: (y, x) for n, (x, y) in pos.items()}
    dx1 = x1 - pos[1][0]
    dy1 = y1 - pos[1][1]
    # translate everything so node 1 is at x1,y1
    pos = {n: (x + dx1, y + dy1) for n, (x, y) in pos.items()}

if pos[2][0] - x1 == -x21:
    # need to flip x-axis around p1
    pos = {n: (x + 2*(x1 - x), y) for n, (x, y) in pos.items()}
if pos[2][1] - y1 == -y21:
    # need to flip y-axis around p1
    pos = {n: (x, y + 2*(y1 - y)) for n, (x, y) in pos.items()}
assert pos[2] == (x2, y2)

# Hmm, didn't need to use the third point... ?!
px3, py3 = pos[3]
assert pos[3] == (x3, y3)

x, y = pos[pk]
b = f"{x},{y}"
print("answer_b:", b)
