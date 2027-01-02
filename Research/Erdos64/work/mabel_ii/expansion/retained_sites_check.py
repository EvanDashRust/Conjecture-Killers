"""Deterministic torso, physical passage and remaining price controls."""
from collections import Counter
from itertools import combinations
from math import log, sqrt
import random

import networkx as nx

rng = random.Random(931052)
stats = Counter()


def torso(H, Y):
    Y = set(Y)
    C = nx.Graph(H.subgraph(Y))
    for U in nx.connected_components(H.subgraph(set(H) - Y)):
        B = sorted(nx.node_boundary(H, U))
        assert len(B) <= 2
        if len(B) == 2:
            C.add_edge(*B)
    return C


def first_piece(G, saved):
    off = sorted(set(G)-saved)
    # Deliberately allow different valid orders.
    rng.shuffle(off)
    for size in range(len(off), 0, -1):
        for U in combinations(off, size):
            if len(nx.node_boundary(G, U)) <= 2 and nx.is_connected(G.subgraph(U)):
                return set(U)
    return set()


def root_cases():
    longest_tail = longest_ratio = 0
    for H in nx.graph_atlas_g():
        if len(H) < 2 or not nx.is_connected(H):
            continue
        for j in range(3):
            domains = set(H)
            root = rng.choice(sorted(H))
            targets = set(rng.sample(sorted(H), rng.randrange(1, len(H)+1)))
            saved = {root} | targets
            G = H.copy()
            while True:
                U = first_piece(G, saved)
                if not U:
                    break
                B = sorted(nx.node_boundary(G, U))
                G.remove_nodes_from(U)
                domains -= U
                if len(B) == 2:
                    G.add_edge(*B)
                old = torso(H, domains)
                assert set(G) == set(old) and nx.utils.graphs_equal(G, old)
                stats["suppression steps"] += 1
            K = frozenset(G)
            for A in combinations(sorted(K), min(2, len(K))):
                assert nx.utils.graphs_equal(torso(nx.Graph(H.subgraph(set(H)-set(A))),
                                                    domains - set(A)),
                                              nx.Graph(G.subgraph(K-set(A))))
                stats["additional loss sets"] += 1
            assert nx.is_connected(G) and saved <= set(G)
            p = q = h = tail = 0
            for a in G:
                stack = [[a]]
                while stack:
                    path = stack.pop()
                    endpoint = path[-1]
                    length = len(path)-1
                    if a == root and endpoint in targets:
                        p = max(p, length)
                    if a in saved and endpoint in saved:
                        q = max(q, length)
                    if saved.isdisjoint(path):
                        tail = max(tail, length)
                    h = max(h, length)
                    stack.extend(path+[v] for v in G[endpoint] if v not in path)
            assert q <= 2*p and tail <= 30*p and h <= 62*p+2
            longest_tail = max(longest_tail, tail)
            longest_ratio = max(longest_ratio, h/max(1, p))
            stats["prescribed target systems"] += 1
            stats["nontrivial tails"] += tail > 0
    print("largest tail and free ratio", longest_tail, longest_ratio)
    graph = nx.cycle_graph(70)
    graph.add_edge(0, 70)
    assert all(len(P) == 2 for P in nx.all_simple_paths(graph, 0, 70))
    assert nx.is_simple_path(graph, list(range(70)))
    assert list(torso(graph, {0, 70}).edges) == [(0, 70)]
    stats["unpriced free-path counterexample"] += 1


def disjoint_restoration():
    for trial in range(300):
        m = rng.randrange(6, 24)
        H = nx.Graph()
        Y = set(range(m))
        S = {-1, -2, -3, -4}
        H.add_nodes_from(Y | S)
        allowed = nx.cycle_graph(m)
        for x in Y:
            for y in Y:
                if x < y and rng.randrange(4) == 0:
                    allowed.add_edge(x, y)
        pos = m
        for a, b in sorted(allowed.edges):
            if rng.randrange(2):
                H.add_edge(a, b)
            for j in range(1+rng.randrange(2)):
                u, v = pos, pos+1
                pos += 2
                H.add_edges_from([(a, u), (u, v), (v, b)])
                for t in (u, v):
                    if rng.randrange(2):
                        H.add_edge(t, rng.choice(sorted(S)))
        for y in Y:
            H.add_edge(y, pos)
            H.add_edge(pos, -1)
            pos += 1
        K = set(rng.sample(sorted(Y), rng.randrange(1, m-1)))
        G = H.subgraph(set(H)-S-K)
        F = torso(G, Y-K)
        assert nx.utils.graphs_equal(F, nx.Graph(allowed.subgraph(Y-K)))
        components = {frozenset(U & Y) for U in nx.connected_components(G) if U & Y}
        assert components == set(map(frozenset, nx.connected_components(F)))
        stats["restored components"] += len(components)
        stats["lost slot incidences"] += sum(len(H[z]) for z in S)


def bands():
    for q in range(3, 700):
        d = 2**q
        W = log(d+10)
        assert sum(sqrt(2**i) for i in range(q+1)) < 4*sqrt(d)
        # log multipliers repeated only over price bands.
        assert (q+1)*W**5 <= 2*W**6
        assert sqrt(sqrt(d)*W*W)*W <= sqrt(d)+W**4
        stats["price schedules"] += 1


if __name__ == "__main__":
    root_cases()
    disjoint_restoration()
    bands()
    for key, value in sorted(stats.items()):
        print(key, value)
    print("OK")
