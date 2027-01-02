"""Run python -B radial_ap_expander_check.py. Finite graph controls."""
from itertools import combinations, permutations
import networkx as nx


def torso_checks():
    totals = [0, 0, 0]
    for G in nx.graph_atlas_g():
        n = len(G)
        if n < 4 or not nx.is_biconnected(G):
            continue
        candidates = []
        for j in range(1, n//2+1):
            for seq in combinations(G, j):
                W = set(seq)
                S = set(nx.node_boundary(G, W))
                if len(S) == 2:
                    candidates.append(W)
        shores = [U for U in candidates if not any(U < V for V in candidates)]
        kept = set(G).difference(*shores)
        if len(kept) < 4:
            continue
        for U, V in combinations(shores, 2):
            assert not U & V
            assert not nx.node_boundary(G, U, V)
            assert set(nx.node_boundary(G,U)) != set(nx.node_boundary(G,V))
        T = G.subgraph(kept).copy()
        for U in shores:
            a, b = sorted(nx.node_boundary(G,U))
            T.add_edge(a,b)
            H = G.subgraph(U|{a,b})
            through = set(v for P in nx.all_simple_paths(H,a,b) for v in P)
            assert U <= through
        assert nx.node_connectivity(T) >= 3
        delta = max(dict(G.degree()).values())
        assert max(dict(T.degree()).values()) <= delta
        for j in range(1,len(T)//2+1):
            for X in combinations(T,j):
                original = set(X)
                for U in shores:
                    if min(nx.node_boundary(G,U)) in X:
                        original |= U
                assert nx.cut_size(G,original) <= delta*nx.cut_size(T,X)
                totals[2] += 1
        totals[0] += 1
        totals[1] += len(shores)
    print("central torsos / compressed sides / assigned cuts", *totals)


def short_ears():
    count = 0
    for k in range(2,8):
        for order in permutations(range(k)):
            left = list(range(k))
            right = [k+t for t in order]
            best = []
            for j in range(2,k+1):
                for seq in combinations(range(k),j):
                    coords = [right[i] for i in seq]
                    if coords == sorted(coords) or coords == sorted(coords,reverse=True):
                        best = list(seq)
            assert len(best)**2 >= k
            path = []
            for j, i in enumerate(best):
                rung = [left[i],2*k+i,right[i]]
                if j%2:
                    rung.reverse()
                if path:
                    a,b = path[-1],rung[0]
                    assert a//k == b//k
                    step = 1 if a < b else -1
                    path.extend(range(a+step,b,step))
                path.extend(rung)
            assert len(set(path)) == len(path)
            count += 1
    print("alternating through distinct selected ears", count)


def tail_checks():
    count = 0
    for r in range(1,12):
        for n in range(4*r+4,4*r+10):
            for a,b in combinations(range(n),2):
                step = 1 if 2*(b-a) >= n else -1
                first = {(a+j*step)%n for j in range(r+1)}
                second = {(b-j*step)%n for j in range(r+1)}
                assert not first & second
                count += 1
    print("two distinct reserved cycle approaches", count)


if __name__ == "__main__":
    torso_checks()
    short_ears()
    tail_checks()
