"""
--- Day 20: A Regular Map ---
https://adventofcode.com/2018/day/20
"""
import networkx as nx
from aocd import data

from aoc_wim.zgrid import manhattan_distance
from aoc_wim.zgrid import ZGrid


def graph(data, z0=0):
    g = nx.Graph()
    g.add_node(z0)
    tails = [z0]
    stack = []
    for s in data[1:-1]:
        if s in "NSEW":
            dz = 2*getattr(ZGrid, s)
            tails[:] = [z + dz for z in tails]
            for z in tails:
                g.add_edge(z - dz, z)
        elif s == "(":
            stack.append(tails)
            new_tails = tails = tails.copy()
        elif s == "|":
            new_tails.extend(tails)
            tails = stack[-1].copy()
        elif s == ")":
            new_tails.extend(tails)
            stack.pop()
            tails = [*{}.fromkeys(new_tails)]
    return g


g = graph(data)
distances = {}
for z in sorted(g.nodes, key=manhattan_distance, reverse=True):
    if z in distances:
        continue
    path = nx.shortest_path(g, 0, z)
    for length, z in enumerate(path):
        distances[z] = length

print("answer_a:", max(distances.values()))
print("answer_b:", sum(d >= 1000 for d in distances.values()))
