"""Finite contact-hull checks independent of the large physical assumptions."""

from collections import Counter
from functools import reduce
from math import gcd
from random import Random

import networkx as nx


def contacts():
    rng, out = Random(9040317), Counter()
    for k in range(3, 8):
        for sample in range(72):
            s = rng.randint(k-1, 31)
            feet = sorted([0, s]+rng.sample(range(1, s), k-2))
            links = list(zip(feet[:-1], feet[1:]))
            n = rng.randint(1, 6)
            W = nx.random_labeled_tree(n, seed=rng)
            W = nx.relabel_nodes(W, {u: -u-1 for u in W})
            G = W.copy()
            for a in feet:
                G.add_edge(a, rng.choice(list(W)))
            G.add_edges_from(links)
            H = G.copy()
            H.add_edge(0, s)
            # Check the curve count and grading in a weighted rail.
            def length(a, b):
                return abs(a-b) if a >= 0 and b >= 0 else 1
            def cost(path):
                return sum(length(x, y) for x, y in zip(path, path[1:]))
            menu = {cost(p) for p in nx.all_simple_paths(G, 0, s)}
            assert s in menu
            w = max(menu)-min(menu)
            assert w > 0
            if nx.is_k_edge_connected(H, 3) and nx.node_connectivity(H) >= 3:
                assert reduce(gcd, (abs(p-s) for p in menu)) in (1, 2)
                for j in feet[1:-1]:
                    for v in W:
                        if G.has_edge(v, j):
                            S = G.copy()
                            S.remove_edges_from(links + [(j, v)])
                            assert nx.has_path(S, 0, s)
                            out["middle edge checks"] += 1
                out["rigid gcd checks"] += 1
            D = nx.Graph()
            D.add_edges_from((x, x+1) for x in range(s))
            D.add_edges_from((a, b) for a, b in G.edges if a < 0 or b < 0)
            d = nx.single_source_shortest_path_length(D, 0)
            delta = [1+d[j]-d[j+1] for j in range(s)]
            assert min(delta) >= 0 and sum(delta) <= w
            bad = set()
            for a in range(s):
                for b in range(a+1, s+1):
                    if 2*sum(delta[a:b]) > b-a:
                        bad.update(range(a,b+1))
            assert len(bad) <= 8*w
            out["true span tests"] += 1
    print("Weighted hulls", dict(out))


def granular():
    rng, out = Random(30428), Counter()
    for _ in range(800):
        number = rng.randint(3, 55)
        size = rng.randint(1, 9)
        step = rng.choice((1, 2))
        menus = []
        for _ in range(number):
            B = rng.randrange(1, size+1)
            A = {0, 1, B}
            A.update(rng.randint(0, B) for _ in range(rng.randint(0, 3)))
            menus.append({step*x for x in A})
        chosen = [rng.choice(sorted(a)) for a in menus]
        W = sum(max(a) for a in menus)
        V = sum(chosen)
        full = {0}
        for a, b in zip(menus, chosen):
            full = {p+x-b for p in full for x in a}
        assert min(full) == -V and max(full) == W-V
        mass = sum(len(a)-1 for a in menus)
        bound = 12*max(max(a) for a in menus)*W
        middle = [t for t in range(-V, W-V+1, step)
                  if min(t+V, W-V-t)*step*mass >= bound]
        assert all(t in full for t in middle)
        out['licensed middle points'] += len(middle)
        out["independent sums"] += 1
        i, j = sorted(rng.sample(range(1, 100), 2))
        spans = [tuple(sorted(rng.sample(range(101), 2))) for _ in range(10)]
        spans.sort(key=lambda x:x[0]-x[1])
        chosen_spans = []
        for a, b in spans:
            if not any(s <= b and a <= t for s, t in chosen_spans):
                chosen_spans.append((a, b))
        width = max(b-a for a, b in spans)
        lost = sum(b-a for a, b in chosen_spans if a <= j and b >= i)
        assert lost <= j-i+2*width
        out["deletion checks"] += 1
    print("Passage choices", dict(out))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    contacts()
    granular()
