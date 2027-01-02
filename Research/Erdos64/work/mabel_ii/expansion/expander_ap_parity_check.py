"""Tests for matched poles with a bounded power. Run python -B expander_ap_parity_check.py."""

import networkx as nx


def first_hits():
    """Small connected networks, with v of degree two and its cycle fixed."""
    count = forced = outside = 0
    for H in nx.graph_atlas_g():
        if len(H)<4 or not nx.is_connected(H):
            continue
        for C in nx.cycle_basis(H):
            c = len(C)
            for i, v in enumerate(C):
                if H.degree(v)!=2:
                    continue
                for x in set(H)-set(C):
                    count += 1
                    hits = set()
                    for path in nx.all_simple_paths(H,x,v):
                        hits.add(next(y for y in path if y in C))
                    assert v not in hits
                    if all(2*((C.index(y)-i)%c)==c for y in hits):
                        assert len(hits)==1
                        forced += 1
                        u = next(iter(hits))
                        X = H.subgraph(set(H)-{u})
                        assert not nx.has_path(X,x,v)
                        B = next(B for B in nx.biconnected_components(H) if
                                 set(C)<=B)
                        assert x not in B
                        assert not (set(B) & nx.node_connected_component(X,x))
                        outside += len(B)>len(C)
    return count, forced, outside


def two_prices():
    checked = 0
    U = 128
    for i in range(15):
        for j in range(15):
            if i == j:
                continue
            for a in range(1,20):
                for p in (2,4,8,16,32):
                    if not (i+a in (j+p,j-p+U)):
                        continue
                    if j<i:
                        assert a+i-j+p in (2*p,U)
                    else:
                        assert j-i < a and p<a
                        if a%2:
                            assert (j-i)%2
                    checked += 1
    return checked


def powers():
    """Different initial and repeated middle sites in any order."""
    n = hits = reversed_order = 0
    H = nx.complete_graph(7)
    for v in list(H):
        for a,b in list(H.edges())[:5]:
            if v in (a,b):
                continue
            for z in set(H)-{a,b,v}:
                A = [p for p in nx.all_simple_paths(H,v,z,cutoff=5)
                     if p[1] == a and len(p)>=4]
                B = [p for p in nx.all_simple_paths(H,v,z,cutoff=5)
                     if p[1] == b and len(p)>=4]
                for P in A:
                    for Q in B:
                        if len(P)!=len(Q):
                            continue
                        n += 1
                        common = [x for x in P[1:-1] if x in Q]
                        if not common:
                            continue
                        u = common[0]
                        i,j = P.index(u),Q.index(u)
                        Z = P[:i+1]+Q[j-1:0:-1]
                        assert len(Z)==len(set(Z))
                        assert len(Z)<=2*len(P)-4
                        hits += 1
                        reversed_order += [x for x in Q if x in common]!=common
    return n, hits, reversed_order


if __name__ == '__main__':
    print('first hits, antipodes, larger blocks', *first_hits())
    print('supplementary image matches', two_prices())
    print('equal length path pairs, hits, inversions', *powers())
