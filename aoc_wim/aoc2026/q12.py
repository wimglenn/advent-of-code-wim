"""
--- Day 12: Unfathomable Workshop ---
https://adventofcode.com/2026/day/12
"""
import heapq
import itertools as it
from collections import Counter
from functools import cache
from aocd import data
from aoc_wim.zgrid import ZGrid


chunks = data.split("\n\n\n")
rgrids = {}
dists = {}
dzs = -1, -1j, 1, 1j
for chunk in chunks:
    a, rgrid, mgrid = chunk.split("\n\n")
    room = a[-3]
    rgrids[room] = ZGrid(rgrid)
    g = ZGrid(mgrid)
    W = g.width
    zL = complex(0, W//2)
    zR = complex(W-1, W//2)
    zU = complex(W//2, 0)
    zD = complex(W//2, W-1)
    zs = {-1: zL, 1: zR, -1j: zU, 1j: zD}
    d = dists[room] = {}
    for k0 in dzs:
        path_lengths = g.bfs(z0=zs[k0])
        for k1 in dzs:
            if k0 != k1 and (k0, k1) not in d:
                if zs[k1] in path_lengths:
                    d[k0, k1] = d[k1, k0] = path_lengths[zs[k1]]
    dists[room] = frozendict(dists[room])
dists = frozendict(dists)


def dijkstra(grid, dists, start_side=-1):
    t = it.count()  # tiebreaker
    dz0 = start_side
    match start_side:
        case -1: z0s = [complex(0, y) for y in range(W)]
        case -1j: z0s = [complex(x, 0) for x in range(W)]
        case 1: z0s = [complex(W-1, y) for y in range(W)]
        case 1j: z0s = [complex(x, W-1) for x in range(W)]
    q = [(0, next(t), [(z0, dz0)]) for z0 in z0s]
    result = {}
    while q:
        d0, _t, path0 = heapq.heappop(q)
        z0, dz0 = path0[-1]
        if (z0, dz0) not in result:
            result[z0, dz0] = d0, path0
            if z0 in grid:
                d = dists[grid[z0]]
                for dz1 in dzs:
                    if (dz0, dz1) in d:
                        d1 = d0 + d[dz0, dz1] + 1
                        path1 = path0 + [(z0 + dz1, -dz1)]
                        heapq.heappush(q, (d1, next(t), path1))
    return result


def get_path(grid, dists, start_side, end_side):
    dist = dijkstra(grid, dists, start_side=start_side)
    min_dist = result = None
    for (z, dz), (d, path) in dist.items():
        if not (0 <= z.real < W) or not (0 <= z.imag < W):
            if dz == -end_side:
                if min_dist is None or d < min_dist:
                    min_dist = d
                    result = path
    return result


@cache
def get_rpath(grid_id, dists, start_side, end_side):
    grid = rgrids[grid_id]
    path = get_path(grid, dists, start_side, end_side)
    result = Counter()
    for i, (z, dz0) in enumerate(path[:-1]):
        dz1 = -path[i+1][1]
        result[grid[z], dz0, dz1] += 1
    return result


c0 = {("T", -1, 1): 1}
for _ in range(9):
    c1 = Counter()
    for (room, z0, z1), count in c0.items():
        rpath = get_rpath(room, dists, start_side=z0, end_side=z1)
        c1 += Counter({k: count*f for k, f in rpath.items()})
    c0 = c1

a = -1
for (r, z0, z1), count in c0.items():
    a += count * (dists[r][z0, z1] + 1)
print("answer_a:", a)
