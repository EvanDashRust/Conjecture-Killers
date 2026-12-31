"""Finite controls for the contact and repeated-label arguments.

These are graph and arithmetic tests only. Synthetic inputs need not
be candidate openings and have no dyadic exclusion imposed.
"""
from itertools import combinations
from random import Random

from check_geodesic_activation import connectivity, path


rng = Random(311226)


def graph_exterior():
    # Connected three-contact parts in randomly sampled 3-connected graphs.
    # Every test verifies external 2-connectivity directly by vertex deletion.
    count = 0
    for _ in range(1100):
        n = rng.randint(4, 10)
        G = {x: set() for x in range(n)}
        density = rng.uniform(.35, .85)
        for x, y in combinations(G, 2):
            if rng.random() < density:
                G[x].add(y)
                G[y].add(x)
        if not connectivity(G):
            continue
        for k in range(1, n - 2):
            for D in map(set, combinations(G, k)):
                contacts = set.union(*(G[x] for x in D)) - D
                if len(contacts) != 3 or any(len(G[x] - D) < 2 for x in contacts):
                    continue
                # In fact connectivity after deletion applies irrespective
                # of whether D is connected when these conditions hold.
                for x in set(G) - D:
                    surviving = set(G) - D - {x}
                    root = {min(surviving)}
                    assert all(path(G, root, {v}, D | {x}) for v in surviving)
                count += 1
    print("three-contact exterior tests", count)


def mode_shifts():
    # The two rails carrying x,y can share neither contacts nor positions.
    names = "XYZ"
    used = set()
    for _ in range(20000):
        bill = {a: rng.randrange(11, 100000) for a in names}
        shift = {(a, b): rng.randint(-10**10, 10**10)
                 for a in names for b in names}
        x, y = [rng.randrange(bill[a]) for a in "XY"]
        m = rng.randrange(100, 20000)
        j = rng.randrange(1, m)
        q = rng.randint(1, 10**11)
        a = rng.choice(names)
        z = rng.randrange(bill[a])
        if (a == "X" and z == x) or (a == "Y" and z == y):
            continue
        backwards = (a == "X" and z < x) or (a == "Y" and z < y)
        used.add((a, backwards))
        if not backwards:
            u = x + j + q + bill[a] - z + shift["X", a]
            v = y + (m - j) + q + bill[a] - z + shift["Y", a]
            off = x - y + shift["X", a] - shift["Y", a]
        else:
            u = bill["X"] - x + j + q + z + shift[a, "X"]
            v = bill["Y"] - y + (m - j) + q + z + shift[a, "Y"]
            off = bill["X"] - x - bill["Y"] + y + shift[a, "X"] - shift[a, "Y"]
        assert u - v - off == 2 * j - m
    assert len(used) == 5
    print("mixed endpoint roles", len(used))


def repeated_cut():
    counts = [0, 0, 0]
    for _ in range(3000):
        n = rng.randrange(8, 60)
        # Generate disjoint intervals of radius 10p in height. Reverse the
        # height order arbitrarily, expanding the X gaps when necessary.
        p = [rng.randrange(1, 30) for _ in range(n)]
        f = [0]
        for i in range(1, n):
            f.append(f[-1] + 10 * (p[i] + p[i-1]) + rng.randrange(1, 20))
        indices = list(range(n))
        rng.shuffle(indices)
        x = [0] * n
        for i, j in zip(indices, indices[1:]):
            x[j] = x[i] + abs(f[j] - f[i]) + rng.randrange(10)
        # Each option goes to a cut site h at a fixed virtual X coordinate.
        # This gives the pairwise X inequalities from the actual proof.
        earlier = {}
        for h in range(n // 2):
            j = rng.randrange(n - 1)
            u, v = indices[j], indices[j + 1]
            hpos = rng.randint(x[u], x[v])
            owners = indices[max(0, j - 1):j + rng.randrange(2, 5)]
            radii = [(max(4 * p[a] + 1, abs(x[a] - hpos)) +
                      rng.randrange(5), a) for a in owners]
            r0, a0 = min(radii)
            for r, a in sorted(radii)[1:]:
                assert abs(x[a] - x[a0]) <= r + r0 <= 2 * r
                earlier[a] = min(earlier.get(a, (10**10, 0, 0)), (r, a0, h))
        selected = []
        loads = {}
        for i in sorted(earlier, key=lambda z: -earlier[z][0]):
            r = earlier[i][0]
            for j in selected:
                R = earlier[j][0]
                if abs(x[i] - x[j]) <= 4 * (r + R):
                    assert abs(f[i] - f[j]) + 10 * p[i] <= 11 * R
                    loads[j].append(i)
                    break
            else:
                selected.append(i)
                loads[i] = [i]
        sites = set()
        labels = set()
        for j in selected:
            R, a0, h = earlier[j]
            assert sites.isdisjoint((j, a0)) and h not in labels
            sites.update((j, a0))
            labels.add(h)
            assert 20 * sum(p[i] for i in loads[j]) <= 22 * R
        counts[0] += len(earlier)
        counts[1] += len(selected)
        counts[2] += len(selected) >= 2
    print("candidate boxes, winners, multiple-winner tests", *counts)


if __name__ == "__main__":
    graph_exterior()
    mode_shifts()
    repeated_cut()
