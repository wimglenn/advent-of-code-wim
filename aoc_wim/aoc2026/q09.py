"""
--- Day 9: Peaceful Parlor ---
https://adventofcode.com/2026/day/9
"""
from collections import deque
from aocd import data
from aoc_wim.zgrid import ZGrid


ms = dict(zip("│─╭╮╰╯", (2, 3, 5, 7, 11, 13)))
must_connect = {
    -1:  "─╭╰",
    -1j: "│╭╮",
    1:   "─╮╯",
    1j:  "│╰╯",
}
ends = {
    "─": (-1, 1),
    "│": (-1j, 1j),
    "╯": (-1, -1j),
    "╰": (1, -1j),
    "╮": (-1, 1j),
    "╭": (1, 1j),
}
can_connect = {k: "." + v for k, v in must_connect.items()}


def microseconds(grid):
    result = 0
    for z, val in grid.items():
        result += ms.get(val, 0) * (1000 * z.real + z.imag + 1)
    return int(result)


def fill_a(grid):
    n = 0
    while n < len(grid):
        n = 0
        for z, g in grid.items():
            if g != ".":
                n += 1
                continue
            for d in can_connect, must_connect:
                gs = [grid.get(z + dz, "#") in d[dz] for dz in (-1, -1j, 1, 1j)]
                match gs:
                    case 0, 0, 1, 1: grid[z] = "╭"
                    case 0, 1, 1, 0: grid[z] = "╰"
                    case 1, 1, 0, 0: grid[z] = "╯"
                    case 1, 0, 0, 1: grid[z] = "╮"
                    case 1, 0, 1, 0: grid[z] = "─"
                    case 0, 1, 0, 1: grid[z] = "│"
                if grid[z] != ".":
                    break
            n += grid[z] == "."


def find_regions(grid):
    segments = {}  # {z: deque([zs])}  these are the pipe characters
    vacant = {}  # {z: choices}   these are the . characters
    for z0, g in grid.items():
        if g == "#":
            continue
        if g == ".":
            choices = set("─│╭╮╰╯")
            for dz in (-1, -1j, 1, 1j):
                if grid.get(z0 + dz, "#") in must_connect[dz]:
                    choices &= set(must_connect[-dz])
                if grid.get(z0 + dz, "#") not in can_connect[dz]:
                    choices -= set(must_connect[-dz])
            vacant[z0] = choices
            continue
        if z0 not in segments:
            segment = deque([z0])
            for dz, append in zip(ends[g], (segment.appendleft, segment.append)):
                z = z0
                while True:
                    z += dz
                    append(z)
                    if grid[z] == ".":
                        break
                    for e in ends[grid[z]]:
                        if e != -dz:
                            dz = e
                            break
            segments.update({z: segment for z in segment})
    return segments, vacant


def fill_b(segments, vacant):
    uniq_segments = {id(x): x for x in segments.values()}.values()
    result = {}
    for z0, *path, z1 in uniq_segments:
        if abs(z1 - z0) == 1 and (len(vacant[z0]) == 2 or len(vacant[z1]) == 2):
            # one of the choices will connect this segment into a small loop, but we aren't
            # allowed to do that because the map must have a single continuous loop. so we can
            # eliminate a choice and fill in for the other option.
            if z0.real > z1.real or (z0.real == z1.real and z0.imag > z1.imag):
                z0, z1 = z1, z0
            dz = z1 - z0
            for g0 in vacant[z0]:
                for g1 in vacant[z1]:
                    if g0 in can_connect[-dz] and g1 in can_connect[dz]:
                        if len(vacant[z0]) == 2:
                            [g_z0] = vacant[z0] - {g0}
                            result[z0] = g_z0
                        if len(vacant[z1]) == 2:
                            [g_z1] = vacant[z1] - {g1}
                            result[z1] = g_z1
    return result


tr = dict(zip("-|F7LJ", "─│╭╮╰╯"))
grid = ZGrid(data.translate(str.maketrans(tr)))
fill_a(grid)
a = microseconds(grid)
print("answer_a:", a)

while grid.z("."):
    segments, vacant = find_regions(grid)
    update = fill_b(segments, vacant)
    grid.update(update)
    fill_a(grid)
b = microseconds(grid)
print("answer_b:", b)
