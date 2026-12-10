"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""
from collections import deque
from aocd import data
from aoc_wim.zgrid import ZGrid
from aoc_wim.search import AStar


class Q10AStar(AStar):

    def __init__(self, state0, target, space, heuristic_data):
        self.space = space
        self._dist = heuristic_data
        super().__init__(state0, target)

    def heuristic(self, state0, state1):
        deltas = [self._dist[z0, z1] for z0, z1 in zip(state0, state1)]
        return max(deltas)

    def adjacent(self, state):
        for dz in -1, -1j, 1, 1j:
            s1 = tuple(z + dz if z + dz in self.space else z for z in state)
            if s1 != state:
                yield s1


def bfs(z0, grid):
    result = {}
    q = deque([(z0, 0)])
    while q:
        z0, d = q.popleft()
        if z0 not in result:
            result[z0] = d
            for z1 in grid.near(z0):
                if grid[z1] != "#":
                    q.append((z1, d+1))
    return result


a = b = 1
for chunk in data.split("\n\n"):
    grid = ZGrid(chunk)
    robots = grid.z("@", first=False)
    shelters = grid.z("S", first=False)
    heuristic = {}
    da = 0
    for z0, z1 in zip(robots, shelters):
        dist = bfs(z1, grid)
        da += dist[z0]
        heuristic.update({(z, z1): d for z, d in dist.items()})
    a *= da

    space = {*grid.z(".", first=False), *robots, *shelters}
    astar = Q10AStar(
        state0=tuple(robots),
        target=tuple(shelters),
        space=space,
        heuristic_data=heuristic,
    )
    astar.run()
    b *= astar.path_length

print("answer_a:", a)
print("answer_b:", b)
