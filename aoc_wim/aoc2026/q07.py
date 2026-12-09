"""
--- Day 7: Lava Flows ---
https://adventofcode.com/2026/day/7
"""
from aocd import data


def parsed(data):
    eqs = []
    zs = []
    for line in data.splitlines():
        if "at" in line:
            a, _is, _at, xy = line.split()
            x, y = map(int, xy.split(","))
            eqs.append({a: 1})
            zs.append(complex(x, y))
        elif "between" in line:
            a, _is, _between, b, _and, c = line.split()
            eqs.append({a: 2, b: -1, c: -1})
            zs.append(0)
        else:
            a, _is, xy, _from, b = line.split()
            x, y = map(int, xy.split(","))
            eqs.append({a: 1, b: -1})
            zs.append(complex(x, y))
    return eqs, zs


def guassian_elim(eqs, zs):
    m = len(zs)
    nodes = sorted(set().union(*eqs))
    h = 0  # init pivot row
    for n in nodes:
        if h >= m:
            break
        i = max(range(h, m), key=lambda i: abs(eqs[i].get(n, 0)))
        if not eqs[i].get(n):  # no pivot
            continue
        # swap rows h, i
        eqs[h], eqs[i] = eqs[i], eqs[h]
        zs[h], zs[i] = zs[i], zs[h]
        # normalize pivot row
        p = eqs[h][n]
        eqs[h] = {n: v / p for n, v in eqs[h].items()}
        zs[h] /= p
        # eliminate above and below pivot
        for i, eq in enumerate(eqs):
            if i != h and n in eq:
                f = eq[n]
                for nh, v in eqs[h].items():
                    nv = eq.get(nh, 0) - f * v
                    if nv:
                        eq[nh] = nv
                    else:
                        eq.pop(nh, None)
                zs[i] -= f * zs[h]
        h += 1
    result = {}
    for eq, z in zip(eqs, zs):
        if len(eq) == 1:
            [(k, v)] = eq.items()
            result[k] = z / v
    return result


eqs, zs = parsed(data)
result = guassian_elim(eqs, zs)

z = result["SHOVEL"]
a = f"{round(z.real)},{round(z.imag)}"
print("answer_a:", a)

if "X" in result:  # don't KeyError for the example data
    z = result["X"]
    b = f"{round(z.real)},{round(z.imag)}"
    print("answer_b:", b)
