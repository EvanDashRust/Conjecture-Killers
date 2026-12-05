"""Construct a physical fan and independently enumerate its paths and cycle lengths."""
import argparse
from collections import Counter


def graph(scale):
    assert scale >= 64 and scale & (scale - 1) == 0
    size = 16 * scale
    adjacency = [set() for _ in range(size + 1)]

    def fresh():
        adjacency.append(set())
        return len(adjacency) - 1

    def edge(x, y):
        assert x != y and y not in adjacency[x]
        adjacency[x].add(y)
        adjacency[y].add(x)

    def path(x, y, length):
        assert length >= 1
        for _ in range(length - 1):
            z = fresh()
            edge(x, z)
            x = z
        edge(x, y)

    def module(x, y, groups):
        a = fresh()
        b = fresh()
        edge(x, a)
        edge(y, b)
        for widths in groups:
            if len(widths) == 1:
                path(a, b, widths[0])
            else:
                p, q = fresh(), fresh()
                edge(a, p)
                edge(q, b)
                for w in widths:
                    path(p, q, w - 2)
        assert len(adjacency[a]) == len(adjacency[b]) == 3

    for x in range(size):
        edge(x, x + 1)
    for j in range(13 * scale // 64 + 1):
        mid_scale = (2 if j % 4 < 2 else 4) * scale
        module(1, 1 + 5 * scale + j,
               ((3*scale//4-j-2, scale-2, scale-1, scale), (mid_scale-3,)))
    module(0, size, ((8*scale-2, 8*scale-1, 8*scale),
                     (15*scale, 16*scale-4, 16*scale-3)))
    return adjacency


def compress(adj, s, t):
    # Retain both terminals so terminal-path lengths are also preserved.
    nodes = {x for x, neighbors in enumerate(adj) if len(neighbors) != 2}
    nodes.update((s, t))
    arcs = {x: [] for x in nodes}
    edge_count = 0
    for x in sorted(nodes):
        for y in adj[x]:
            prev, cur, length = x, y, 1
            while cur not in nodes:
                z, = adj[cur] - {prev}
                prev, cur = cur, z
                length += 1
            assert x != cur
            if x < cur:
                arcs[x].append((cur, length, edge_count))
                arcs[cur].append((x, length, edge_count))
                edge_count += 1
    assert sum(w for row in arcs.values() for _, w, _ in row) == sum(map(len, adj))
    return arcs


def check(scale):
    s, t = 0, 16*scale
    adj = graph(scale)
    arcs = compress(adj, s, t)
    transit = Counter()
    cycles = set()
    for root in arcs:
        def dfs(u, seen, last, dist):
            if root == s and u == t:
                transit[dist] += 1
            for v, w, e in arcs[u]:
                if e == last:
                    continue
                if v == root:
                    cycles.add(dist + w)
                elif v >= root and v not in seen:
                    dfs(v, seen | {v}, e, dist + w)
        dfs(root, {root}, -1, 0)
    assert set(cycles).isdisjoint(1 << k for k in range(2, len(adj).bit_length()))
    assert min(transit) == 8*scale and max(transit) == 16*scale and transit[16*scale] == 1
    print(dict(scale=scale, order=len(adj), degrees=dict(Counter(map(len, adj))),
               min_terminal=min(transit), max_terminal=max(transit),
               distinct_cycle_lengths=len(cycles),
               dyadics_checked=[1 << k for k in range(2, len(adj).bit_length())]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('scale', nargs='*', default=[64, 128], type=int)
    for scale in parser.parse_args().scale:
        check(scale)
