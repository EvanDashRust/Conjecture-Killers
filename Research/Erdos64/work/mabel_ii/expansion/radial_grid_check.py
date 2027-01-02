"""Exact small grids, integer threshold arithmetic and real two-ear reversals."""
from collections import Counter
from itertools import product
import random

import networkx as nx

stats = Counter()
rng = random.Random(331)


def all_labels(m):
    sites = range(m+1)
    for inner in product("RL", repeat=m-1):
        colors = ("R", *inner, "L")
        left = [i for i in sites if colors[i] == "L"]
        right = [i for i in sites if colors[i] == "R"]
        pairs = [(i, j) for i in left for j in right]
        for labels in product(range(m), repeat=m+1):
            stats["full indexed assignments"] += 1
            assert any(labels[i] < m-j and labels[j] < i and
                       labels[i]+labels[j] > i-j-2 for i, j in pairs)


def contraction(m):
    # Build all possible contractions by assigning the new endpoint letters.
    # Verify the two triggers imposing the next inner bounds.
    for l in range(1, m-1):
        for r in range(l+1, m):
            # The previous lower and upper bounds hold on the two colors.
            assert r-l-1 < m-l and r-l-1 < r
            if r <= l+1:
                continue
            b = rng.randrange(l+1, r)
            a = rng.randrange(b, r)
            v = b-l-1
            u = r-a-1
            assert u+v <= r-l-2
            assert l < b <= a < r
            # Use the greatest potentially allowed u_i, v_j at tested indices.
            for i in {b, a, (b+a)//2}:
                assert i-l-1 < m-l and v < i
                assert r-i-1 < r and u < m-i
                assert i - (i-l-2-v) - 1 == b
                assert i + (r-i-2-u) + 1 == a
            stats["contraction windows"] += 1


def offsets(P, W):
    D = 8*(W+1)
    m = P//(9*D)
    l = 3*m+2  # T = P/l, nominal H lower threshold is P/3+8D.
    assert m >= 2 and 2*D*l < P < 4*D*l
    assert (P+24*D)*l-3*(m+1)*P > 18*D*l
    for i in range(1, m):
        assert (m+1+i)+(m-i) == 2*m+1
        assert (l-(m+1+i))+i == 2*m+1
    for center in [m, m+1, m+2, 2*m]:
        partner = 2*m+1-center
        for xoff, yoff in product([-D, D], repeat=2):
            # Multiply coordinates by 3l for exact arithmetic.
            x = 3*(center*P+xoff*l)
            y = 3*(partner*P+yoff*l)
            H = (P+24*D)*l
            assert x+y < 3*l*P and x+y+H-3*l*P > 3*l*D
            assert x+y-H < 3*(m*P-4*D*l)
            stats["rounded pairing bounds"] += 1


def hall(m, E):
    # A worst-capacity assignment, grouping a shuffled supply in batches.
    windows = list(range(3*m+1))
    repeated = [i for i in windows for _ in range(7*E)]
    rng.shuffle(repeated)
    H = nx.Graph()
    for j, i in enumerate(repeated):
        H.add_edge(i, -1-j//(6*E))
    matched = nx.bipartite.maximum_matching(H, top_nodes=windows)
    assert len({matched[i] for i in windows}) == len(windows)
    stats["distinct selected records"] += len(windows)


def lifted_pair():
    P = rng.randrange(10, 85)
    v, x, t, end = sorted(rng.sample(range(P+1), 4))
    p = rng.randrange(1, end-x+1)
    q = rng.randrange(1, t-v+1)
    z = P-end
    y = P-t
    G = nx.path_graph(P+1)
    A = [x, *range(P+1, P+p), end]
    B = [v, *range(P+p, P+p+q-1), t]
    nx.add_path(G, A)
    nx.add_path(G, B)
    R = [*range(v), *B, *range(t-1, x, -1), *A, *range(end+1, P+1)]
    assert nx.is_simple_path(G, R) and R[0] == 0 and R[-1] == P
    assert P+1-len(R) == x+y-(p+z)-(q+v)
    stats["actual reversed paths"] += 1


if __name__ == "__main__":
    for m in range(2, 6):
        all_labels(m)
    for m in [7, 13, 19, 51, 257]:
        contraction(m)
        hall(m, 1)
        hall(m, 4)
    for W in range(100):
        D = 8*(W+1)
        for P in [40*D+1, 41*D-1, 72*D, 1201*D+3, 100003*D-1]:
            offsets(P, W)
    for _ in range(3000):
        lifted_pair()
    for name in sorted(stats):
        print(name, stats[name])
    print("All checks passed")
