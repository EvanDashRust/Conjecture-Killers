"""Check the combinatorial assertions of star_layers.md, not embedded loss."""
from itertools import combinations
from random import Random


def trials():
    rng = Random(641007)
    npaths = layers = marks = nchecks = extensions = 0
    for _ in range(1200):
        n = rng.randrange(5, 16)
        u, v = n, 0
        r = {j: set() for j in range(n+1)}

        def add(a, b):
            r[a].add(b)
            r[b].add(a)

        for j in range(n):
            add(j, (j+1) % n)
            add(j, u)
        for i, j in combinations(range(n), 2):
            if rng.randrange(11) == 0:
                add(i, j)
        e = rng.randrange(n)
        ab = {e, (e+1) % n}
        z = ab | {u, v}
        labels = {i for i in range(1, n) if rng.randrange(5) == 0}
        s, physical = set(), set()
        todo = [((v,), 0)]
        longest = (v,)
        while todo:
            path, extra = todo.pop()
            npaths += 1
            end = path[-1]
            if end in labels:
                s.add(len(path)-1)
                physical.add(len(path)-1+extra)
            if len(path) > len(longest):
                longest = path
            todo.extend((path + (i,), extra+int({i, end} == ab))
                        for i in r[end] - {u} - set(path))
        assert s <= physical | {d-1 for d in physical}

        f = {j: set(r[j]) for j in r}
        for i in labels | {v}:
            f[u].remove(i)
            f[i].remove(u)
        a, b = sorted(ab)
        f[a].remove(b)
        f[b].remove(a)

        p = longest[:rng.randrange(2, len(longest)+1)]
        for depth in range(1, 7):
            sources = {x for i, x in enumerate(p) if not s & set(range(i, i+depth+1))}
            paid = set(p) - sources
            assert len(paid) <= (depth+1)*len(s)
            assert not sources & labels
            frontier = set(sources)
            reach = set(p)
            for t in range(1, depth+1):
                prev = reach | z
                frontier = {w for a in frontier for w in r[a] if w != u} - reach
                extensions += len(frontier)
                assert not frontier & labels
                reach |= frontier
                curr = reach | z
                marked = z | paid | (curr-prev)
                marks += len(marked)
                layers += 1
                for w in curr-marked:
                    assert r[w] == f[w] and r[w] <= curr
                    nchecks += 1
    print("rooted paths", npaths, "layers", layers, "new visits", extensions)
    print("marks with multiplicity", marks, "full-star checks", nchecks)


def arithmetic():
    checks = 0
    for c in range(2, 70):
        for d in range(1, 15):
            for h in range(1, 40):
                m = 8*c*max(h, d+1)+7
                distance = m//(8*c*h)
                assert (1+d+(distance+1)*h)*c*8 <= 3*m
                for w in (m+1, 2*m, 10*m):
                    lower = (w+c-1)//c-(1+d+(distance+1)*h)
                    assert lower*(2*c) >= w
                    checks += 1
    print("recurrence checks", checks)


if __name__ == "__main__":
    trials()
    arithmetic()
