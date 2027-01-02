"""Endpoint selection and whole-order radius guards in ap_diameter."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng = Random(640046)
stats = Counter()


def placement():
    for b in range(12, 150):
        for _ in range(60):
            length = rng.randrange(2**b, 2**(b+1))
            D = length//128
            i = rng.randrange(length)
            v = rng.randrange(10, D+1)
            s = rng.randrange(1, v-3)
            u = rng.randrange(1, v-s-1)
            Q = 1 << (b-1)
            assert 4*Q >= length and 2*Q <= length
            k = (Q-v+1)//2
            j = i+k if 2*i < length else i-k
            assert i != j and 0 <= j < length
            for cost in (1, s, rng.randrange(1, s+1)):
                answer = Q-2*abs(i-j)-cost
                assert u <= answer <= v
                assert answer+cost+2*k == Q
                stats["strip closures"] += 1
            S = 1 << (b-5)
            assert length//128 < S and 32*S <= length <= 64*S
            assert 13*S+10 < length
            stats["mixed power contradictions"] += 1


def depth():
    for drops in product((0, 1), repeat=6):
        if any(x == y == 0 for x, y in zip(drops, drops[1:])):
            continue
        assert sum(drops) >= 3
        for n in range(10, 80):
            N = (n+1)//2
            assert n <= 2*N and n//2+2-sum(drops) < N
            stats["strict order guards"] += 1


def edges():
    for _ in range(200):
        G = nx.random_labeled_tree(20, seed=rng)
        for __ in range(30):
            a, b = rng.sample(list(G), 2)
            G.add_edge(a, b)
        T = nx.bfs_tree(G, 0).to_undirected()
        h = nx.eccentricity(G, 0)
        deleted = rng.sample(sorted(G.edges), rng.randrange(12))
        G.remove_edges_from(deleted)
        T.remove_edges_from(deleted)
        rel = {}
        groups = list(nx.connected_components(T))
        for i, group in enumerate(groups):
            assert nx.diameter(T.subgraph(group)) <= 2*h
            for v in group:
                rel[v] = i
        assert len(groups) <= len(deleted)+1
        for part in nx.connected_components(G):
            size = len({rel[v] for v in part})
            assert nx.diameter(G.subgraph(part)) <= size*(2*h+1)-1
            stats["surviving components"] += 1


if __name__ == "__main__":
    placement()
    depth()
    edges()
    for key in sorted(stats):
        print(key, stats[key])
