"""Finite checks for shared_mark_depth, shared_mark_torso and shared_mark_groups.

Fixtures need not avoid dyadics. Only assertions with their local hypotheses
are tested. The asymptotic path, boundary and terminal inputs are not tested.
"""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(811746)
counts = Counter()


def subsets(vs, lo=0, hi=None):
    a = sorted(vs)
    for m in range(lo, min(hi if hi is not None else len(a), len(a))+1):
        for b in combinations(a, m):
            yield set(b)


def boundary(g, s):
    return set().union(*(set(g[v]) for v in s)) - s


def priced_paths(g, a, b, mark):
    return [(len(p)-1, len(set(p) & mark)) for p in nx.all_simple_paths(g, a, b)]


def cycle_ear(g, x, y, S):
    h = g.copy()
    h.remove_edge(x, y)
    cycle = nx.shortest_path(h, x, y)
    D = nx.Graph()
    nx.add_cycle(D, cycle)
    segments = [cycle[1:-1]]
    while S-set(D):
        v = min(S-set(D))
        # Construct a fan by an explicit vertex-disjoint path test.
        h = g.copy()
        sink = max(g)+1
        h.add_edges_from((w, sink) for w in D)
        routes = []
        for p in nx.node_disjoint_paths(h, v, sink, cutoff=2):
            j = next(i for i, w in enumerate(p) if w in D)
            routes.append(p[:j+1])
        assert len(routes) == 2
        ear = routes[0][::-1]+routes[1][1:]
        assert len(ear) == len(set(ear)) and set(ear[1:-1]).isdisjoint(D)
        segments.append(ear[1:-1])
        nx.add_path(D, ear)
        counts["new_ears"] += 1
    assert nx.is_biconnected(D) and set(D) >= S
    assert sum(map(len, segments)) == len(D)-2
    assert set().union(*map(set, segments)) == set(D)-{x,y}
    assert all(nx.is_simple_path(g, p) for p in segments)
    return set(D)


def maximal_pieces(g, S, y):
    avail = set(g)-S-set(g[y])
    # Recover all maximal components by all pairs of exterior sites.
    possible = set()
    for u, v in combinations(g, 2):
        for component in nx.connected_components(g.subgraph(set(g)-{u,v})):
            if component <= avail:
                assert boundary(g, component) == {u,v}
                possible.add(frozenset(component))
    maximal = [p for p in possible if not any(p < q for q in possible)]
    for p, q in combinations(maximal, 2):
        assert not p & q and not boundary(g,p) & q
    return maximal


def check_torso(g, x, y, S, M):
    H = g.copy()
    H.remove_edge(x, y)
    t = max((q for p, q in priced_paths(H,x,y,M)), default=0)
    D = cycle_ear(g, x, y, S)
    pieces = maximal_pieces(g, S, y)
    cap = max([0]+[len(M & u) for u in pieces])
    L = g.copy()
    for u in pieces:
        a,b = sorted(boundary(g,u))
        L.remove_nodes_from(u)
        L.add_edge(a,b)
    assert nx.is_biconnected(L)
    counts["compressed_sets"] += len(pieces)
    # Each cycle may include the artificial exit.
    if len(g) <= 8:
        for c in nx.simple_cycles(g):
            assert len(set(c)&M) <= 2*t
            counts["two_arc_charges"] += 1
    outside = g.subgraph(set(g)-D)
    actual_blocks = list(map(set, nx.biconnected_components(g.subgraph(set(g)-{y}))))
    for block in actual_blocks:
        verts = (block-D) & set(L)
        if len(verts) < 2:
            continue
        # The proof only tests paths in one connected part missing D.
        for cut in subsets(L, 0, 2):
            K = L.subgraph(set(L)-cut)
            for part in nx.connected_components(outside.subgraph(block-D)):
                pos = (part & verts)-cut
                if len(pos) >= 2:
                    assert pos <= nx.node_connected_component(K,min(pos))
                    counts["torso_inseparability"] += 1
    for a,b in combinations(outside, 2):
        for p in nx.all_simple_paths(outside,a,b):
            assert len(set(p)&M) <= 17*t+12*cap+9
            if any(set(p) <= block for block in actual_blocks):
                assert len(set(p)&M) <= 5*t+4*cap+3
                counts["single_block_paths"] += 1
            else:
                counts["several_block_paths"] += 1
    counts["artificial_exit_graphs"] += 1


def rooted_cycle(g, r, m):
    c = next(c for c in nx.simple_cycles(g) if r in c and m in c)
    j = c.index(r)
    c = c[j:]+c[:j]
    residual = set(g)-set(c)
    for u in subsets(residual, 1):
        if not nx.is_connected(g.subgraph(u)):
            continue
        target = min(u)
        q = nx.shortest_path(g.subgraph(set(g)-{r}), c[1], target)
        j = next(i for i,v in enumerate(q) if v in u)
        i = max(i for i in range(j) if q[i] in c)
        a = c.index(q[i])
        arc = c[:a+1] if m in c[:a+1] else [r]+c[a:][::-1]
        approach = arc+q[i+1:j+1]
        assert nx.is_simple_path(g, approach)
        assert m in approach and set(approach) & u == {q[j]}
        for v in u:
            order = nx.shortest_path(g.subgraph(u), q[j], v)
            assert nx.is_simple_path(g, approach+order[1:])
            counts["rooted_extensions"] += 1


def pendant(g):
    cand = []
    for s in subsets(g, 1, 4):
        if len(boundary(g,s)) == 1 and nx.is_connected(g.subgraph(s)):
            cand.append(s)
    for p,q in combinations(cand, 2):
        if p&q and p-q and q-p:
            assert p|q == set(g)
            counts["crossing_pendant_pairs"] += 1
    for b in (1,2,3):
        if len(g) <= 2*b:
            continue
        keep = [p for p in cand if len(p) <= b and
                not any(p < q and len(q) <= b for q in cand)]
        assert all(p.isdisjoint(q) for p,q in combinations(keep,2))
        incidences = {min(p) for p in keep}
        for _ in range(3):
            tested = {v for v in g if rng.getrandbits(1)}-incidences
            used = [p for p in keep if p & tested]
            assert all(boundary(g,tested)&p for p in used)
            assert len(used) <= len(boundary(g,tested))
            counts["distinct_pendant_charges"] += 1


def synthetic():
    # A chain of port bodies with one path of length two or three
    # across each. Route alternatives are combinations on a single path.
    for n in range(1, 8):
        g = nx.Graph()
        sites = []
        for i in range(n):
            a,b = n+1+2*i,n+2+2*i
            g.add_edges_from([(i,a),(i,b),(a,b),(a,i+1),(b,i+1)])
            sites.append({a,b})
        for mask in product((0,1),repeat=n):
            path = [0]
            for i,item in enumerate(mask):
                a,b = sorted(sites[i])
                path.extend([a,b,i+1] if item else [a,i+1])
            assert nx.is_simple_path(g,path)
            assert len(path)-1 == 2*n+sum(mask)
            counts["independent_transits"] += 1
        g.add_edge(n,0)
        assert nx.is_biconnected(g)
        check_torso(g,0,n,{0,n},{min(s) for s in sites})
    # Long chains with off-path labels and real articulation transitions.
    for n in range(3,12):
        # K2 links along a path with one extra exit per site.
        g = nx.path_graph(n)
        g.add_edges_from((i,n) for i in range(n))
        assert nx.is_biconnected(g)
        check_torso(g,0,n,{0,n},set(range(1,n)))
    for n in range(5,10):
        # A ladder turns every second rung into a marked slot.
        g = nx.ladder_graph(n)
        marks = set()
        for i in range(1,n):
            g.remove_edge(i,n+i)
            j = 2*n+i
            nx.add_path(g,[i,j,n+i])
            marks.add(j)
        check_torso(g,0,n,{0,n},marks)


if __name__ == "__main__":
    assert __debug__
    for g in nx.graph_atlas_g():
        if not g or not nx.is_connected(g):
            continue
        pendant(g)
        if len(g) < 3 or not nx.is_biconnected(g):
            continue
        for i in range(2):
            x,y = rng.choice(list(g.edges))
            if i:
                x,y = y,x
            S = {x,y} | {v for v in g if i and rng.randrange(3)==0}
            M = {v for v in g if rng.getrandbits(1)}-S
            check_torso(g,x,y,S,M)
            rooted_cycle(g,x,rng.choice(list(g)))
    synthetic()
    for k in sorted(counts):
        print(k, counts[k])
    print("PASS. Local finite geometry only. No first-witness or limit calculation.")
