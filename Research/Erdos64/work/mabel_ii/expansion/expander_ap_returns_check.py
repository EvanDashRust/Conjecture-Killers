"""Finite tests for the multi-rail, nested and directional arguments.

Run python -B expander_ap_returns_check.py with NetworkX installed.
"""
from itertools import combinations, product

import networkx as nx


def rung(rank, z, r):
    if z in (0, r):
        return ('side', z // r, rank)
    return ('rung', rank, z)


def ladder(h, r):
    G = nx.Graph()
    for side in (0, 1):
        nx.add_path(G, [('side', side, j) for j in range(h+1)])
    for j in range(h+1):
        nx.add_path(G, [rung(j,z,r) for z in range(r+1)])
    return G


def direct(side, j, z, r, steps):
    out = []
    for rank in range(j):
        out.append(('side', side, rank))
        if rank < steps:
            out.extend(rung(rank, w if side == 0 else r-w, r)
                       for w in range(1,r+1))
            side = 1-side
    sign = 1 if side == 0 else -1
    out.extend(rung(j, i, r) for i in range(side*r, z+sign, sign))
    return out


def directions():
    tested = crossings = ordinary = 0
    for h in range(3,17):
        for r in range(2,9):
            G = ladder(h, r)
            L = 2*h+r
            for j in range(h+1):
                k, rest = divmod(h-j,r)
                if rest or 2*k>j:
                    continue
                seen = set()
                for i in range(2*k+1):
                    for z in range(1,r):
                        p = direct(0,j,z,r,i)
                        q = direct(1,j,z,r,2*k-i)
                        assert p[-1] == q[-1]
                        assert nx.is_simple_path(G,p)
                        assert nx.is_simple_path(G,q)
                        assert len(p)+len(q)-2 == L
                        assert len(p)-1 == j+i*r+(z if i%2==0 else r-z)
                        seen.add(len(p)-1)
                        crossings += len(set(p)&set(q)) > 1
                        tested += 1
                assert len(seen) == (2*k+1)*(r-1)
    for w in range(1,11):
        U = 256
        for p, q in product((1,2,4,8,16,32), repeat=2):
            for j in sorted({abs(p-q), U-p-q}-{0}):
                i = 0
                if i+p != j+q and i-p != j-q and i-p+U != j+q:
                    continue
                S = j-i+p+q
                assert S & (S-1) == 0
                if max(p,q)>2*w:
                    assert j-i>w
                ordinary += 1
    return tested, crossings, ordinary


def nested():
    checked = visited = 0
    for d in range(2,9):
        X = ladder(d, d)
        X.remove_nodes_from(rung(0,z,d) for z in range(1,d))
        a, b = ('side',0,0), ('side',1,0)
        through = list(nx.all_simple_paths(X,a,b))
        assert len(through) == d
        assert max(map(len, through)) == 3*d+1
        checked += len(through)
        for P in through:
            assert sum(v[0]=='rung' for v in P) == d-1
        W = nx.Graph()
        k, M = 4, 3
        for i in range(k-1):
            sub = nx.relabel_nodes(X, {v:('v',i,v) for v in X})
            W = nx.compose(W, nx.relabel_nodes(sub, {('v',i,a):i,
                                                   ('v',i,b):i+1}))
        W.add_edges_from(combinations(range(k),2))
        H = nx.Graph()
        for index, (x,y) in enumerate(W.edges()):
            nx.add_path(H, [x]+[('z',index,t) for t in range(1,M)]+[y])
        assert nx.is_biconnected(H)
        assert all(len(C)%3 == 0 for C in nx.cycle_basis(H))
        U = H.copy()
        U.add_edges_from(('hub', v) for v in H)
        assert nx.is_biconnected(U)
        visited += len(U)
    return checked, visited


def cross():
    """Check every permutation of tiny rung orders after formal cuts."""
    from itertools import permutations
    tested = through = 0
    for k in range(2,6):
        for perm in permutations(range(k)):
            P, Q = list(range(k)), list(range(k,2*k))
            G = nx.Graph()
            nx.add_path(G,P)
            nx.add_path(G,Q)
            middle = set(range(2*k,3*k))
            for i, j in enumerate(perm):
                nx.add_path(G,[P[i],2*k+i,Q[j]])
            for path in nx.all_simple_paths(G, P[0], P[-1]):
                for cut in range(1,k):
                    H = nx.path_graph(path)
                    before = sum(H.degree(v) for v in middle if v in H)
                    H.remove_edges_from([(P[cut-1],P[cut]),
                                         (Q[cut-1],Q[cut])])
                    assert nx.number_connected_components(H) <= 3
                    assert before == sum(H.degree(v) for v in middle if v in H)
                    assert all(H.degree(v)==2 for v in middle if v in H)
                    through += before//2
                    tested += 1
    return tested, through


if __name__ == '__main__':
    print('formal deletions and preserved rungs', *cross())
    print('nested crossings and total construction order', *nested())
    print('directions, overlapping pairs, coincidences', *directions())
