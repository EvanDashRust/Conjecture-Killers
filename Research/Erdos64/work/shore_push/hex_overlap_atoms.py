"""Enumerate actual first hexagon attachments under girth six and C8,C16 avoidance."""
from collections import Counter
import json

import networkx as nx


def ring_edges(vertices):
    return {tuple(sorted((u, v))) for u, v in zip(vertices, vertices[1:] + vertices[:1])}


def cycles(g, sizes):
    for s in g:
        stack = [[s, v] for v in g[s] if v > s]
        while stack:
            p = stack.pop()
            if len(p) in sizes and p[1] < p[-1] and s in g[p[-1]]:
                yield tuple(p)
            if len(p) < max(sizes):
                stack.extend(p+[v] for v in g[p[-1]] if v > s and v not in p)


def hex_extensions(g, forbidden=frozenset({3, 4, 5, 8, 16}), required_vertex=None,
                   ring_length=6):
    """Every new ring shares an old edge. New vertices are named by encounter order."""
    n = len(g)
    old = {tuple(sorted(e)) for e in g.edges()}
    seen = set()
    for s, t in sorted(old):
        if required_vertex is not None and required_vertex not in (s, t):
            continue
        # Starting along either orientation is unnecessary: reverse the new ring if needed.
        stack = [([s, t], n)]
        while stack:
            path, fresh = stack.pop()
            if len(path) == ring_length:
                new = frozenset(ring_edges(path) - old)
                if not new or new in seen:
                    continue
                seen.add(new)
                degrees = Counter(v for e in new for v in e)
                if required_vertex is not None and required_vertex not in degrees:
                    continue
                if any((g.degree(v) if v < n else 0) + d > 3 for v, d in degrees.items()):
                    continue
                h = g.copy()
                h.add_edges_from(new)
                if next(cycles(h, forbidden), None) is None:
                    yield h
                continue
            u = path[-1]
            for v in range(fresh+1):
                if v in path:
                    continue
                if u < n and v < n and g.has_edge(u, v):
                    stack.append((path+[v], fresh))
                elif (u >= n or g.degree(u) < 3) and (v >= n or g.degree(v) < 3):
                    stack.append((path+[v], fresh + int(v == fresh)))


def insert(reps, g):
    if any(nx.is_isomorphic(g, h) for h in reps if len(g) == len(h) and
           g.number_of_edges() == h.number_of_edges()):
        return False
    reps.append(g)
    return True


def profile(g):
    rims = [ring_edges(list(c)) for c in cycles(g, {6})]
    q = nx.Graph()
    q.add_nodes_from(range(len(rims)))
    pure = True
    for i, a in enumerate(rims):
        for j, b in enumerate(rims[:i]):
            if a & b:
                q.add_edge(i, j)
                pure &= len(a & b) == 1
    return pure, any(nx.triangles(q).values()), rims


def code(g):
    order = nx.convert_node_labels_to_integers(g, ordering='sorted')
    return nx.to_graph6_bytes(order, header=False).decode().strip()


def main():
    two = []
    for h in hex_extensions(nx.cycle_graph(6)):
        insert(two, h)
    triangle = []
    for g in two:
        if not profile(g)[0]:
            continue
        for h in hex_extensions(g):
            pure, tri, _ = profile(h)
            if pure and tri:
                insert(triangle, h)
    layers = []
    current = triangle
    while current:
        layers.append([code(g) for g in current])
        following = []
        for g in current:
            for h in hex_extensions(g):
                if profile(h)[0]:
                    insert(following, h)
        current = following
    theta = nx.Graph()
    for j in range(3):
        nx.add_path(theta, [0, 2+j, 5+j, 1])
    atoms = []
    for h in hex_extensions(theta):
        insert(atoms, h)
    summary = []
    for h in atoms:
        rims = [ring_edges(list(c)) for c in cycles(h, {6})]
        outside = [r for r in rims if r-ring_edges_theta(theta)]
        summary.append(dict(sites=len(h), new_rings=len(outside), code=code(h),
                            old_edge_counts=sorted(len(r & ring_edges_theta(theta)) for r in outside)))
    # Three rings sharing the three different incident edges at one cubic site.
    tripod = nx.star_graph(3)
    for i, (a, b) in enumerate(((1, 2), (2, 3), (3, 1))):
        nx.add_path(tripod, [a, 4+3*i, 5+3*i, 6+3*i, b])
    concurrent = []
    current = [tripod]
    while current:
        concurrent.append([dict(code=code(g), sites=len(g),
                                bivalent=sum(d == 2 for _, d in g.degree())) for g in current])
        following = []
        for g in current:
            for h in hex_extensions(g):
                insert(following, h)
        current = following
    print(json.dumps(dict(pure_triangle_extensions=layers, concurrent_extensions=concurrent,
                          single_theta_extensions=summary), sort_keys=True))


def ring_edges_theta(g):
    return {tuple(sorted(e)) for e in g.edges()}


if __name__ == '__main__':
    main()
