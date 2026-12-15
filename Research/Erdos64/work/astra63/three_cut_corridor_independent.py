"""Independent interval construction of the two-ended small-torso operators."""
from itertools import permutations
from partial3_edge_replay import atom, circuits
from argparse import ArgumentParser
from pathlib import Path


limit = (1 << 33) - 1
powers = (4, 8, 16, 32)
spectra = (((0, 0),) * 3, ((1, 2),) * 3, ((2, 6), (2, 6), (3, 6)),
           ((3, 14), (3, 14), (5, 14)))
choices = sorted({q for t in spectra for q in permutations(t)})


def segment(lo, hi):
    return (((1 << (hi + 1)) - (1 << lo)) & limit) if lo <= hi else 0


def canon(key):
    bad, rows = key[:3], [key[i:i+4] for i in (3, 7, 11)]
    results = []
    for p in permutations(range(3)):
        first = tuple(bad[i] for i in p)
        permuted = sorted(tuple(row[i] for i in p) + (row[3],) for row in rows)
        results.append(first + tuple(z for row in permuted for z in row))
    return min(results)


def operators():
    raw = set()
    for kind, orbits in [("K4", (1,)), ("K33", (1, 3)), ("Q3", (1, 3, 7))]:
        n, edges = atom(kind)
        traced = circuits(n, edges)
        for hole in orbits:
            bare = []
            other = []
            for root, charge, turns in traced:
                via = next((j for u, j in turns if u == hole), 3)
                active = tuple((u, j) for u, j in turns if u != hole)
                (bare if root is None and via == 3 else other).append(
                    (root, charge, via, active))
            sites = tuple(v for v in range(1, n) if v != hole)
            assigned = {}
            def prices(charge, steps):
                lo = hi = charge
                for v, j in steps:
                    a, b = assigned[v][j]
                    lo += a
                    hi += b
                return lo, hi
            groups = {u: [] for u in sites}
            for _,charge,_,steps in bare:
                groups[max(v for v,j in steps)].append((charge,steps))
            def extend(k):
                if k < len(sites):
                    v = sites[k]
                    for state in choices:
                        assigned[v] = state
                        good = True
                        for charge, steps in groups[v]:
                            lo, hi = prices(charge, steps)
                            if any(lo <= d <= hi for d in powers):
                                good = False
                                break
                        if good:
                            extend(k + 1)
                    return
                op = [0] * 15
                for root, charge, via, steps in other:
                    lo, hi = prices(charge, steps)
                    if root is None:
                        for d in powers:
                            op[via] |= segment(max(0,d-hi),d-lo)
                    else:
                        op[3+4*root+via] |= segment(lo,hi)
                raw.add(tuple(op))
            extend(0)
    return sorted({canon(row) for row in raw})


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("output", type=Path, help="temporary integer input for the C# reach check")
    args = parser.parse_args()
    recovered = operators()
    print("operators modulo independent socket permutations:", len(recovered))
    args.output.write_text("\n".join(" ".join(map(str, row)) for row in recovered) + "\n")
