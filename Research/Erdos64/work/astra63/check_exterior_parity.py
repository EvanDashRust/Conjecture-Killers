"""Finite projection and prefix checks for exterior_parity.md. Python 3.10+."""
from itertools import combinations


def edge(a, b):
    return min(a, b), max(a, b)


def wheel(n):
    return {edge(i, (i+1) % n) for i in range(n)} | {(i, n) for i in range(n)}


def expand(edges, menus):
    adj = {}

    def add(a, b):
        assert a != b and a not in adj.get(b, set())
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)

    for f in sorted(edges):
        s, t = f
        for d in menus.get(f, (1,)):
            a = s
            for i in range(d-1):
                b = f, d, i
                add(a, b)
                a = b
            add(a, t)
    return adj


def paths(adj, s, t, avoid=frozenset()):
    if s in avoid or t in avoid:
        return
    todo = [(s, frozenset((s,)))]
    while todo:
        v, seen = todo.pop()
        if v == t:
            yield seen
        else:
            for w in adj[v] - seen - avoid:
                todo.append((w, seen | {w}))


def lengths(adj, s, t, avoid=frozenset()):
    return {len(vs)-1 for vs in paths(adj, s, t, avoid)}


def movement(adj, e, g):
    options = set()
    for a, b in (g, g[::-1]):
        for p in paths(adj, e[0], a):
            for q in paths(adj, e[1], b, p):
                options.add(len(p)+len(q)-2)
    return options


def projection():
    tests = [wheel(i) for i in range(3, 7)]
    tests.append({(i, j) for i in range(3) for j in range(3, 6)})
    tests.append({edge(i, j) for i, j in combinations(range(8), 2)
                  if i ^ j in (1, 2, 4)})
    count = shared = alternatives = 0
    for r in tests:
        for e in sorted(r):
            for g in sorted(r - {e}):
                other = r - {e, g}
                for f in (min(other), max(other)):
                    menus = {f: (2, 3)}
                    remainder = expand(other, menus)
                    v = movement(remainder, e, g)
                    w = lengths(remainder, *g)
                    assert v and w
                    for old in ((2,), (2, 5), (3, 4, 7)):
                        real = expand(other | {e}, {**menus, e: old})
                        j = lengths(real, *g)
                        assert j == w | {a+b for a in v for b in old}
                        assert max(j) == max(max(w), max(old)+max(v))
                        count += 1
                        shared += bool(set(e) & set(g))
                        alternatives += len(j)
    print("physical exterior projections", count, "shared", shared,
          "different prices summed", alternatives)


def star():
    cases = prices = unions = 0
    for n in range(4, 10):
        u, v = n, 0
        g = edge(u, v)
        r = wheel(n)
        y = {f for f in r if u not in f}
        for e in sorted(y):
            graph = expand(y, {e: (2,)})
            ends = {i: lengths(graph, v, i) for i in range(1, n)}
            for mask in range(1, 1 << (n-1)):
                a = {i for i in ends if mask & (1 << (i-1))}
                menus = {edge(x, u): (2+(x % 3), 3+(x % 3)) for x in a}
                real = expand(r - {g}, {e: (2,), **menus})
                j = lengths(real, v, u)
                manual = {l+d for x in ends for l in ends[x]
                          for d in menus.get(edge(x, u), (1,))}
                assert j == manual
                b = set().union(*(ends[x] for x in a))
                intervals = {(l, l+max(menus[edge(x, u)])) for x in a for l in ends[x]}
                union = {z for l, h in intervals for z in range(l, h+1)}
                assert b <= union
                for parity in (0, 1):
                    targets = {d for d in j if d % 2 == parity}
                    assert all(any(l <= d <= h for d in targets) for l, h in intervals)
                    assert len(union) <= 18*len(targets)
                cases += 1
                prices += len(j)
                unions += len(b)
    print("star exteriors", cases, "through prices summed", prices,
          "prefix set sizes summed", unions)


if __name__ == "__main__":
    projection()
    star()
