"""Elementary verification of rotations and exact price lifts, Python 3.10+."""
from collections import Counter
from itertools import combinations, permutations

assert __debug__


def cubics(n):
    G = [set() for _ in range(n)]

    def extend(i):
        if i == n:
            yield [set(row) for row in G]
            return
        choices = [j for j in range(i+1, n) if len(G[j]) < 3]
        for extra in combinations(choices, 3 - len(G[i])):
            for j in extra:
                G[j].add(i)
                G[i].add(j)
            yield from extend(i+1)
            for j in extra:
                G[j].remove(i)
                G[i].remove(j)

    yield from extend(0)


def paths(G, r, x):
    stack = [(r,)]
    while stack:
        p = stack.pop()
        if p[-1] == x:
            yield p
        else:
            stack.extend(p + (w,) for w in G[p[-1]] - set(p))


def verify(G, counts):
    V = set(range(len(G)))
    for r, x in combinations(V, 2):
        if x not in G[r]:
            for u in G[x]:
                J = [set(row) for row in G]
                J[x].remove(u)
                J[u].remove(x)
                J[x].add(r)
                J[r].add(x)
                assert len(J[x]) == 3 and len(J[u]) == 2 and len(J[r]) == 4
                assert sum(map(len, G)) == sum(map(len, J))
                old = Counter(len(p) for p in paths(G, r, x) if p[-2] != u)
                new = Counter(len(p) for p in paths(J, r, x) if len(p) > 2)
                assert old == new
                counts["edge exchanges"] += 1
            for v in G[r] & G[x]:
                J = [row - {v} for row in G]
                J[v].clear()
                J[r].add(x)
                J[x].add(r)
                assert sorted(len(J[i]) for i in V - {v}) == [2] + [3]*(len(G)-2)
                for p in paths(J, r, x):
                    if len(p) > 2:
                        assert all(b in G[a] for a, b in zip(p, p[1:]))
                        assert v not in p and x in G[v] and r in G[v]
                        counts["angle lifts"] += 1
            continue
        common = G[r] & G[x]
        if len(common) > 1:
            continue
        neighbors = (G[r] | G[x]) - {r, x}
        assert len(neighbors) == 4 - len(common)
        core = [row - {r, x} for row in G]
        for a, b in combinations(neighbors, 2):
            shared = G[a] & G[b] & {r, x}
            for p in paths(core, a, b):
                if shared:
                    counts["unchanged contraction lifts"] += 1
                    continue
                assert not {a, b} & common
                assert (a in G[r] and b in G[x]) or (a in G[x] and b in G[r])
                counts["one-longer contraction lifts"] += 1


if __name__ == "__main__":
    counts = Counter()
    for n in (4, 6):
        for G in cubics(n):
            counts["labelled cubic graphs"] += 1
            verify(G, counts)
    for size in range(1, 10):
        for pairs in combinations(tuple((x, y) for x in range(3) for y in range(3)), size):
            if min(len(set(L)) for L in zip(*pairs)) < 2:
                continue
            assert any(a != c and b != d for (a, b), (c, d) in combinations(pairs, 2))
            counts["incidence patterns"] += 1
    # In the sole-high case at distance two the proposed new edge
    # would close a square. Test all ordered labels of this pattern.
    for q, b, h, x in permutations(range(4)):
        J = [set() for _ in range(4)]
        for a, v in ((q, b), (b, h), (h, x), (x, q)):
            J[a].add(v)
            J[v].add(a)
        assert (q, b, h, x) in paths(J, q, x)
        counts["square orientations"] += 1
    for k in sorted(counts):
        print(k, counts[k])
    print("PASS small rotations and lifts only")
