"""Independent finite controls for direct_split.md. Python standard library only."""

from fractions import Fraction
from itertools import combinations, pairwise, product
from random import Random

L, K = 20, 40


def edge(x, y):
    return min(x, y), max(x, y)


def cycles(adj):
    """Unique simple cycles by least first vertex and first/last ordering."""
    for start in adj:
        path = [start]
        seen = {start}

        def search(start=start, path=path, seen=seen):
            v = path[-1]
            for w in adj[v]:
                if w == start:
                    if len(path) >= 3 and path[1] < v:
                        yield tuple(path)
                elif w > start and w not in seen:
                    path.append(w)
                    seen.add(w)
                    yield from search()
                    seen.remove(w)
                    path.pop()

        yield from search()


def classes(adj, cs):
    parent = {edge(v, w): edge(v, w) for v in adj for w in adj[v]}

    def root(e):
        while parent[e] != e:
            e = parent[e]
        return e

    for cycle in cs:
        if len(cycle) >= L:
            continue
        first = root(edge(*cycle[:2]))
        for i, v in enumerate(cycle):
            parent[root(edge(cycle[i - 1], v))] = first
    return {e: root(e) for e in parent}


def core(adj, groups):
    """The class-port incidence 2-core, with real vertices as integers."""
    graph = {v: set() for v in adj}
    for e, q in groups.items():
        graph.setdefault(q, set()).update(e)
        for v in e:
            graph[v].add(q)
    while True:
        remove = [x for x in graph if len(graph[x]) < 2]
        if not remove:
            return set(graph)
        for x in remove:
            for y in graph.pop(x):
                graph[y].remove(x)


def petals(common, labels, short=False):
    """One common X site, a short cycle per record and a long outside return."""
    adj = {0: set()}
    H = {}
    records = []

    def site():
        v = len(adj)
        adj[v] = set()
        return v

    def join(u, v):
        assert u != v and u not in adj[v]
        adj[v].add(u)
        adj[u].add(v)

    for pos, pair in zip(common, labels):
        path = [0 if i == pos else site() for i in range(3 if short else 7)]
        ring = path + ([site(), site()] if short else [])
        for i, x in enumerate(ring):
            join(x, ring[i - 1])
        tail = [ring[1 if short else 2]]
        tail.extend(site() for _ in range(K - 1))
        tail.append(ring[3])
        for x, y in pairwise(tail):
            join(x, y)
        for name, tip in zip(pair, [path[0], path[-1]]):
            if name not in H:
                H[name] = site()
            join(tip, H[name])
        records.append(path)
    return adj, set(H.values()), records


def check_graph(common, labels, short=False):
    G, H, paths = petals(common, labels, short)
    X = {u: ns - H for u, ns in G.items() if u not in H}
    cs = list(cycles(G))
    lengths = {len(c) for c in cs}
    assert max(lengths) > K and not any(L <= j <= K for j in lengths)
    B = classes(G, cs)
    C = classes(X, list(cycles(X)))
    I = core(X, C)
    original = []
    selected = set()
    for p in paths:
        keys = {C[edge(x, y)] for x, y in pairwise(p)}
        assert len(keys) == 1 and keys <= I
        assert p[0] not in I and p[-1] not in I
        selected |= keys
        original.append(B[edge(*p[:2])])
    assert len(selected) == len(paths)
    # All record classes contain site 0 in X, so equal original class
    # already means equal component in B-H here.
    return lengths, len(set(original))


def geometry():
    a, nr = check_graph([2, 2, 2], [(0, 1), (2, 3), (4, 5)])
    assert a == {7, 41, 46} and nr == 3
    b, nr = check_graph([2, 2, 2], [(0, 1), (0, 2), (0, 3)])
    assert nr == 1 and not any(j & (j - 1) == 0 for j in b)
    q, nr = check_graph([1, 1, 1], [(0, 1), (2, 3), (4, 5)], short=True)
    assert q == {5, 42, 43} and nr == 3
    tested = forbidden = 0
    for i, j, x, y in product(range(1, 6), range(1, 6), range(2), range(2)):
        arms = [i + 1 if not x else 7 - i, j + 1 if not y else 7 - j]
        if max(arms) > 5:
            continue
        labels = [[1, 2], [3, 4]]
        labels[0][x] = labels[1][y] = 0
        lens, classes_in_G = check_graph([i, j], labels)
        assert sum(arms) in lens and classes_in_G == 1
        forbidden += int(any(j & (j - 1) == 0 for j in lens))
        tested += 1
    print("three_separate_petals", sorted(a))
    print("three_classes_one_group", sorted(b))
    print("short_type", sorted(q))
    print("same_label_intersections", tested, "with_dyadic", forbidden)


def sampling():
    """Enumerate correlated hub samples, including shared labels across centers.

    Abstract supports below test only random thinning and private geometries,
    not the 2-degeneracy assertion on a physical graph.
    """
    rng = Random(831215)
    masks = groups = total_conflicts = 0
    for r in [2, 4]:
        h = 2 * r + 1
        u = 4
        for trial in range(16):
            labels = [rng.sample(range(h), 2 * r) for _ in range(u)]
            legs = [(i, j) for i in range(u) for j in range(2 * r)]
            # Each pair of opposite-length legs is one record.
            support = {
                (i, j): {(i, j, k) for k in range(2 if j < r else 4)} for i, j in legs
            }
            supply = {leg: len(support[leg]) for leg in legs}
            for t in range(trial):
                (i, j), (a, b) = rng.sample(legs, 2)
                if i == a or labels[i][j] == labels[a][b]:
                    continue
                if not supply[i, j] or not supply[a, b]:
                    continue
                for e in [(i, j), (a, b)]:
                    supply[e] -= 1
                    support[e].remove((*e, supply[e]))
                    support[e].add(("conflict", t))
            conflicts = [
                (x, y) for x, y in combinations(legs, 2) if support[x] & support[y]
            ]
            total_conflicts += len(conflicts)
            hits = cost = left = mass = 0
            for mask in range(1 << h):
                masks += 1
                weight = (r - 1) ** (h - mask.bit_count())
                mass += weight
                chosen = {leg for leg in legs if mask & (1 << labels[leg[0]][leg[1]])}
                good = {}
                for i in range(u):
                    starts = [(i, j) for j in range(r) if (i, j) in chosen]
                    ends = [(i, j) for j in range(r, 2 * r) if (i, j) in chosen]
                    if starts and ends:
                        good[i] = (starts[0], ends[0])
                hits += len(good) * weight
                losses = 0
                for x, y in conflicts:
                    if x in chosen and y in chosen:
                        losses += 1
                        if x[0] in good and y[0] in good:
                            del good[x[0]]
                cost += losses * weight
                left += len(good) * weight
                used = set()
                for x, y in good.values():
                    assert labels[x[0]][x[1]] != labels[y[0]][y[1]]
                    for z in (x, y):
                        assert used.isdisjoint(support[z])
                        used.update(support[z])
            assert mass == r**h
            assert Fraction(hits, mass) == u * (1 - Fraction(r - 1, r) ** r) ** 2
            assert Fraction(cost, mass) == Fraction(len(conflicts), r**2)
            assert left >= hits - cost
            groups += 1
    print(
        "sampling_groups",
        groups,
        "weighted_masks",
        masks,
        "leg_conflicts",
        total_conflicts,
    )


def arithmetic():
    T = 1024
    assert 1 + Fraction(128 * T, 128 * T - 1) > 2
    assert Fraction(1, 4) - Fraction(6, 128) >= Fraction(1, 8)
    # z <= 6(h+y). Verify both coefficients of the discard cost.
    for h, y, target in [(1, 0, 36), (0, 1, 42)]:
        z = 6 * (h + y)
        discard = 2 * h + 2 * (h + y) + 2 * y + 6 * y + z + 2 * (h + z) + 2 * (y + z)
        assert discard == target
    assert 36 + 42 * 14 == 624 and 42 * 7 == 294
    coefficient = Fraction((624 + 14 * 128 * T + 32) * T, T - 294) + 6
    assert coefficient <= 3_000_000
    print("upper_coefficient", coefficient)


if __name__ == "__main__":
    geometry()
    sampling()
    arithmetic()
    print("all_direct_split_controls_passed")
