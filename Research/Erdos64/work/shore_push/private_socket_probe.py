"""Exhaust the induced interiors of small prisms for the private first-step claim."""

from collections import Counter
from itertools import combinations
from math import gcd


def prism(n):
    return [
        {(v // n) * n + (v + 1) % n, (v // n) * n + (v - 1) % n, (v + n) % (2 * n)}
        for v in range(2 * n)
    ]


def path_family(adj, a, b):
    paths = []

    def walk(path):
        v = path[-1]
        if v == b:
            paths.append(tuple(path))
            return
        for w in adj[v] - set(path):
            walk(path + [w])

    walk([a])
    return paths


def reaches_socket(adj, path, sockets):
    x = path[1]
    if x in sockets:
        return True
    seen = set(path)
    frontier = {x}
    while frontier:
        nxt = set().union(*(adj[v] for v in frontier)) - seen
        if nxt & sockets:
            return True
        seen |= nxt
        frontier = nxt
    return False


def check(n):
    host = prism(n)
    totals = Counter()
    for mask in range(1, 1 << (2 * n)):
        sites = {i for i in range(2 * n) if (mask >> i) & 1}
        if len(sites) > 8:
            continue
        adj = {v: host[v] & sites for v in sites}
        anchor = min(sites)
        seen = {anchor}
        todo = [anchor]
        while todo:
            fresh = adj[todo.pop()] - seen
            seen |= fresh
            todo.extend(fresh)
        if seen != sites:
            continue
        halfedges = [(v, a) for v in sites for a in host[v] - sites]
        for (x, a), (y, b) in combinations(halfedges, 2):
            if a == b:
                continue
            net = {v: adj[v].copy() for v in sites}
            net.update({a: {x}, b: {y}})
            net[x].add(a)
            net[y].add(b)
            paths = path_family(net, a, b)
            common = gcd(*(len(p) - 1 for p in paths))
            while common and common % 2 == 0:
                common //= 2
            if common <= 1:
                continue
            sockets = {v for v in sites if len(net[v]) < 3}
            for family in (paths, [p[::-1] for p in paths]):
                assert any(reaches_socket(net, p, sockets) for p in family)
                totals['oriented'] += 1
                totals['some_reference_fails'] += any(not reaches_socket(net, p, sockets) for p in family)
                totals['odd_gcd_' + str(common)] += 1
    return dict(totals)


if __name__ == '__main__':
    for size in (3, 4, 5, 6):
        print(f'{size}-prism', check(size))
