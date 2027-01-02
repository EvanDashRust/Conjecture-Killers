"""Finite route tests at a bare extended base with one or two short foot legs."""
from functools import lru_cache
from itertools import combinations

from base_closure import bare, graph, routes, powers, v, b, s, y

hubs = {s, y}
left = ((9, 14), (14, 15), (15, s))
right = ((9, 16), (16, 17), (17, y))


def motif(k):
    return bare+left+(right if k == 2 else ())


def add_path(e, i, j, d):
    n = len(graph(e))
    path = [i]+list(range(n, n+d-1))+[j]
    return e+tuple(zip(path, path[1:]))


@lru_cache(None)
def admitted(k, i, j, d):
    """Necessary conditions for one physical arc off the entire motif and hubs."""
    e = motif(k)
    g = graph(e)
    if d == 1 and g[i] & (1 << j):
        return False
    if d == 2 and j == 9 and i in (0, 8):
        return False
    if any(d+x in powers for x in routes(g, i, j)):
        return False
    f = graph(add_path(e, i, j, d))
    new = set(routes(f, s, y))
    small = d <= 8 or i not in hubs and j not in hubs
    other = new if small else set(routes(g, s, y))
    return not any(a+b in powers for a in new for b in other)


@lru_cache(None)
def table(k):
    g = graph(motif(k))
    return {(i, j): tuple(d for d in range(1, 16) if admitted(k, i, j, d))
            for i, j in combinations(sorted(set(range(len(g)))-{v,b}), 2)
            if {i,j} != hubs}


def expand(k, removed, cubic=(), restrictions=()):
    """Relax simple paths to sums on the surviving contact visits."""
    g = graph(motif(k))
    costs = {i: [] for i in set(range(len(g)))-set(removed)}
    for (i, j), ds in table(k).items():
        if i not in costs or j not in costs:
            continue
        if i not in cubic and j not in cubic:
            for d in ds:
                if (i, j, d) in restrictions:
                    continue
                costs[i].append((j, d))
                costs[j].append((i, d))
    for i, j in motif(k):
        if i in costs and j in costs:
            costs[i].append((j, 1))
            costs[j].append((i, 1))
    return costs


def options(costs, start, ends, cap=15):
    out = {x: set() for x in ends}
    def rec(u, path, p):
        if u in ends:
            out[u].add(p)
        if u in hubs:
            return
        for a, w in costs[u]:
            if a not in path and p+w <= cap:
                rec(a, path | {a}, p+w)
    rec(start, {start}, 0)
    return {i: sorted(d) for i, d in out.items()}
