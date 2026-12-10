"""
--- Day 10: Icy Expanse ---
https://adventofcode.com/2026/day/10
"""
from aocd import data
from aoc_wim.zgrid import manhattan_distance
from aoc_wim.zgrid import ZGrid
from aoc_wim.search import AStar


class Q10AStar(AStar):

    def __init__(self, state0, target, space):
        self.space = space
        super().__init__(state0, target)

    def heuristic(self, state0, state1):
        deltas = [manhattan_distance(z0, z1) for z0, z1 in zip(state0, state1)]
        return max(deltas)

    def adjacent(self, state):
        for dz in -1, -1j, 1, 1j:
            s1 = tuple(z + dz if z + dz in self.space else z for z in state)
            if s1 != state:
                yield s1


a = b = 1
for chunk in data.split("\n\n"):
    grid = ZGrid(chunk)
    robots = grid.z("@", first=False)
    shelters = grid.z("S", first=False)
    a *= sum(grid.path_length(z0, z1, extra="@S") for z0, z1 in zip(robots, shelters))

    space = {*grid.z(".", first=False), *robots, *shelters}
    astar = Q10AStar(state0=tuple(robots), target=tuple(shelters), space=space)
    astar.run()
    b *= astar.path_length

print("answer_a:", a)
print("answer_b:", b)
