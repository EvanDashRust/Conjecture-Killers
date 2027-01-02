"""Finite checks of punctured strips, serial payments and ranked allocations.

All graphs are model fixtures for the finite graph implications. There is
no claim that they are large dyadic-free examples.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx


def projection(H):
    tree = nx.Graph()
    tree.add_nodes_from(H)
    blocks = {}
    for i, block in enumerate(nx.biconnected_components(H)):
        center = ("block", i)
        tree.add_edges_from((x, center) for x in block)
        for edge in H.subgraph(block).edges():
            blocks[frozenset(edge)] = center
    assert nx.is_forest(tree)
    return tree, blocks


def label_forest(tree, labels):
    T = tree.copy()
    while True:
        leaves = [x for x in T if x not in labels and T.degree(x) < 2]
        if not leaves:
            break
        T.remove_nodes_from(leaves)
    split = {x for x in T if x in labels or T.degree(x) >= 3}
    assert sum(T.degree(x) for x in split) <= 4*len(labels)
    open_segments = []
    for part in nx.connected_components(T.subgraph(set(T)-split)):
        ends = list(nx.node_boundary(T, part))
        assert len(ends) == 2
        row = nx.shortest_path(T, *ends)[1:-1]
        assert set(row) == set(part)
        open_segments.append([x for x in row if isinstance(x, int)])
    return T, split, open_segments


def serial():
    rng, C = Random(16415), Counter()
    # X has short cycles by using the added label edges. The punctured
    # graph has multiple independent long series of true articulation sites.
    for leaves in range(3, 11):
        G = nx.Graph()
        G.add_nodes_from(range(leaves+1))
        B = set(range(leaves))
        paths = []
        for leaf in sorted(B):
            site, order = leaves, []
            for _ in range(9+2*leaf):
                v = len(G)
                G.add_edge(site, v)
                if rng.randrange(2):
                    # Occupy a second edge instead of the short diagonal.
                    w = len(G)
                    G.add_edges_from([(site, w), (w, v)])
                    order.append(w)
                order.append(v)
                site = v
            G.add_edge(site, leaf)
            j = 0
            while j+3 <= len(order):
                l = rng.randrange(3, 8)
                paths.append(order[j:j+l])
                j += l
        X = G.copy()
        X.add_edges_from(combinations(sorted(B), 2))
        assert nx.is_biconnected(X)
        f = nx.single_source_shortest_path_length(G.subgraph(set(G)-B), leaves)
        tree, owner = projection(G)
        T, split, segments = label_forest(tree, B)
        which = {x: i for i, row in enumerate(segments) for x in row}
        witnesses = {}
        ranges = {i: [] for i in range(len(segments))}
        occupied = set()
        for P in paths:
            route = nx.shortest_path(tree, P[0], P[-1])
            edges = {frozenset(e) for e in zip(route, route[1:])}
            assert not edges.intersection(occupied)
            occupied.update(edges)
            changes = {}
            for x, v, y in zip(P, P[1:], P[2:]):
                if owner[frozenset((x, v))] == owner[frozenset((v, y))]:
                    continue
                assert v in route
                # Construct the local generator explicitly and trim at its
                # two different label hits around v.
                C0 = [v]+nx.shortest_path(X.subgraph(set(X)-{v}), x, y)+[v]
                hits = [i for i, w in enumerate(C0) if w in B]
                assert len(hits) == 2 and C0[hits[0]] != C0[hits[-1]]
                clipped = C0[hits[-1]:]+C0[1:hits[0]+1]
                assert len(clipped) == len(set(clipped))
                assert all(G.has_edge(a,b) for a,b in zip(clipped, clipped[1:]))
                assert v in T
                C["clipped"] += 1
                if v not in split:
                    i = which[v]
                    assert set(segments[i]) <= set(clipped)
                    witnesses.setdefault(i, clipped)
                    changes.setdefault(i, []).append(v)
            for i, vs in changes.items():
                Q = witnesses[i]
                a, b = sorted([Q.index(vs[0]), Q.index(vs[-1])])
                assert not B.intersection(Q[a:b+1])
                ranges[i].append((a, b))
        for i, ints in ranges.items():
            if not ints:
                continue
            Q = witnesses[i]
            for (a, b), (u, v) in combinations(ints, 2):
                assert b < u or v < a
            assert sum(abs(f[Q[a]]-f[Q[b]]) for a, b in ints) <= len(Q)-1
            C["split runs"] += len(ints)
            C["segments"] += 1
    print("Serial clipping", C["clipped"], "changes",
          C["split runs"], "disjoint ranges", C["segments"], "label segments")


def separator(H, f, a, b):
    nodes = {x for x in H if a <= f[x] <= b}
    F = nx.DiGraph()
    for x in nodes:
        F.add_edge((x, 0), (x, 1), capacity=1)
        if f[x] == a:
            F.add_edge("in", (x, 0), capacity=len(H))
        if f[x] == b:
            F.add_edge((x, 1), "out", capacity=len(H))
        for y in H[x]:
            if y in nodes:
                F.add_edge((x, 1), (y, 0), capacity=len(H))
    value, (U, V) = nx.minimum_cut(F, "in", "out")
    D = {x for x in nodes if (x,0) in U and (x,1) in V}
    assert value == len(D)
    for part in nx.connected_components(H.subgraph(set(H)-D)):
        assert max(f[x] for x in part) < b or min(f[x] for x in part) > a
    return D


def strips():
    rng, C = Random(8439), Counter()
    for trial in range(8):
        X, B = nx.Graph(), set(range(4))
        X.add_nodes_from(B)
        F, f = [], {}
        R = 23+trial
        for i in range(3):
            w = rng.randrange(2, 5)
            H = nx.grid_2d_graph(w, R+7)
            H = nx.relabel_nodes(H, {x:(i,*x) for x in H})
            f.update({x:x[-1] for x in H})
            X.update(H)
            for j in B:
                for s in range(w):
                    for l in (0, R+6):
                        X.add_edge(j, (i,s,l))
                for x in rng.sample(sorted(H), 8):
                    X.add_edge(j, x)
            F.append(H)
        assert nx.is_biconnected(X)
        art, cut, vertices = set(), set(), set(B)
        for H in F:
            aa, bb = 3, 3+R
            a, b = aa+R//3, bb-R//3
            left = separator(H, f, aa, a)
            right = separator(H, f, b, bb)
            whole = separator(H, f, aa, bb)
            assert len(whole) <= min(len(left), len(right))
            both = left | right
            cut.update(both)
            middle = {x for x in H if a <= f[x] <= b}
            art.update(middle)
            vertices.update(middle | both)
            for comp in nx.connected_components(H.subgraph(set(H)-both)):
                if middle.intersection(comp):
                    vertices.update(comp)
                    assert all(aa <= f[x] <= bb for x in comp)
            C["strips"] += 1
        W = X.subgraph(vertices)
        assert art <= set(W)
        assert all(W.degree(x) == X.degree(x) for x in vertices - B - cut)
        C["stars"] += len(vertices - B - cut)
        C["label returns"] += sum(1 for x in vertices-B for y in W[x] if y in B)
    print("Two-ended cuts", C["strips"], "strips", C["stars"],
          "restored stars", C["label returns"], "shared-label edges")


def assignments():
    rng, C = Random(417), Counter()
    for n in range(5, 17):
        for trial in range(6):
            G = nx.path_graph(n)
            for _ in range(n//3):
                G.add_edge(*rng.sample(range(n), 2))
            Y = sorted(rng.sample(range(n), min(n, 7)))
            balls = {x:set(nx.single_source_shortest_path_length(
                G, x, cutoff=1+trial%3)) for x in Y}
            U = set().union(*balls.values())
            F0 = nx.DiGraph()
            F0.add_node("out", demand=len(U))
            for u in U:
                F0.add_node(("v",u), demand=-1)
                for x in Y:
                    if u in balls[x]:
                        F0.add_edge(("v",u), ("x",x), capacity=1)
            for x in Y:
                for j in range(len(balls[x])):
                    piece = ("piece",x,j)
                    F0.add_edge(("x",x), piece, capacity=1, weight=2*j+1)
                    F0.add_edge(piece, "out", capacity=1)
            sol = nx.min_cost_flow(F0)
            load = {x:sum(sol["x",x].values()) for x in Y}
            assert min(load.values()) >= 1 and sum(load.values()) == len(U)
            order = sorted(load, key=load.get)
            reach = nx.DiGraph()
            reach.add_nodes_from(Y)
            for u in U:
                owner = next(x for x in Y if sol["v",u].get(("x",x),0))
                reach.add_edges_from((x,owner) for x in Y if u in balls[x])
            for j,x in enumerate(order):
                A = set(order[:j+1])
                A.update(set().union(*(nx.descendants(reach,y) for y in A)))
                assert max(load[y] for y in A) <= load[x]+1
                assert sum(load[y] for y in A) == len(set().union(*(balls[y] for y in A)))
                C["ranks"] += 1
    print("Minimum-square allocation", C["ranks"], "ranked reachable closures")


def products():
    tested = 0
    for b in range(4, 13):
        d = F(1,b)
        p = 1/(1-d)
        for L in range(2, 1500):
            k = 1
            while b**k < L:
                k += 1
            assert 3**k <= 3*L
            assert L*d**k <= 1
            assert sum(d**j for j in range(k)) == p*(1-d**k)
            assert sum((j+1)*d**j for j in range(k)) <= p*p
            tested += 1
    print("Exact products", tested, "parameter rows")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    serial()
    strips()
    assignments()
    products()
