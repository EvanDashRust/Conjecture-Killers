"""Check the rail order for the three changes in geodesic_weak.md.

Each of the two jumps stands for a private internal path. Its endpoints
are listed, and its interior is disjoint from the rail and the other
jump. The proof of such availability is separate from this check.
"""
from itertools import chain


def rail(start, end):
    step = 1 if end >= start else -1
    return range(start, end + step, step)


def check():
    counts = [0, 0, 0]
    for y in range(3, 21):
        for z in range(1, y):
            for e in range(z):
                for a in range(1, z):  # the partner a', with original start 0
                    if a == e:
                        continue
                    for f in range(max(e, a) + 1, y + 1):
                        if z < f and e < a:
                            kind = 0
                            runs = rail(e, 0), rail(z, a), rail(y, f)
                            jumps = [(0, z), (a, y)]
                        elif z < f:
                            kind = 1
                            runs = rail(e, z), rail(0, a), rail(y, f)
                            jumps = [(z, 0), (a, y)]
                        else:
                            kind = 2
                            runs = rail(e, a), [y], rail(z, f)
                            jumps = [(a, y), (y, z)]
                        walk = list(chain.from_iterable(runs))
                        assert walk[0] == e and walk[-1] == f
                        assert len(set(walk)) == len(walk)
                        assert min(walk) >= 0 and max(walk) <= y
                        assert [(u[-1], v[0]) for u, v in zip(runs, runs[1:])] == jumps
                        counts[kind] += 1
    assert sum(counts) == 93366
    print("Passed", sum(counts), "rail walks", counts)


if __name__ == "__main__":
    check()
