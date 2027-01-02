"""Actual paths at the two-rail and signed-label interfaces. Use Python 3 and NetworkX."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import random
import networkx as nx

stats = Counter()
rng = random.Random(837)


def core(H, W, contacts):
    L = set(contacts)
    seen = set(L)
    for a, b in combinations(L, 2):
        for p in nx.all_simple_paths(H.subgraph(W|{a,b}), a,b):
            seen.update(p)
    if len(L) == 1:
        assert seen == L
        stats["one rail contact"] += 1
    else:
        assert nx.is_connected(H.subgraph(seen - L))
        assert not ((nx.node_boundary(H,L) & W) - seen)
        stats["branched rail core"] += 1
    for C in nx.connected_components(H.subgraph(W-seen)):
        assert len(set(nx.node_boundary(H,C)) & seen) == 1
        stats["core single attachments"] += 1
    return seen


def cycle(H, p):
    assert len(p) > 3 and p[-1] == p[0]
    assert nx.is_simple_path(H, p[:-1]) and H.has_edge(p[-2],p[-1])


def physical_bridge(G):
    # A long distance separating two independent small rail cores.
    H = nx.path_graph(21)
    AA, TT = set(range(4)), set(range(17,21))
    s, t = -3, -2
    H.add_edges_from([(s,0), (20,t)])
    Q = [s] + list(range(21)) + [t]
    D = len(Q)-1
    records = []
    for j in range(3):
        a = 21 + 120*j
        L = {a+x for x in G}
        R = {a+80+x for x in G}
        H.add_nodes_from(L | R)
        for x,y in G.edges():
            H.add_edge(a+x,a+y)
            H.add_edge(a+80+x,a+80+y)
        # A long bridge in a component W off the rails.
        H.add_edges_from(zip(range(a+10,a+68),range(a+11,a+69)))
        H.add_edge(a,a+10)
        H.add_edge(a+68,a+80)
        A = {j} if rng.randrange(2) == 0 else {j,j+1}
        T = {17+j} if rng.randrange(2) == 0 else {17+j,18+j}
        for c in sorted(A):
            H.add_edge(c,rng.choice(sorted(L)))
        for c in sorted(T):
            H.add_edge(c,rng.choice(sorted(R)))
        W = L|R|set(range(a+10,a+69))
        X = core(H,W,A)
        Y = core(H,W,T)
        assert not X & Y and not list(nx.edge_boundary(H,X,Y))
        V = nx.node_connected_component(H.subgraph(W-X-Y), a+40)
        x,y = [next(iter(set(nx.node_boundary(H,V)) & C)) for C in (X,Y)]
        assert set(nx.node_boundary(H,V)) == {x,y}
        def approach(rail, k):
            return min((nx.shortest_path(H.subgraph(rail),i,k) for i in sorted(rail & set(Q))), key=len)
        p,q = approach(X,x), approach(Y,y)
        dx,dy = Q.index(p[0]),Q.index(q[0])
        U = H.subgraph(V|{x,y}).copy()
        if U.has_edge(x,y):
            U.remove_edge(x,y)
        for f in nx.all_simple_paths(U,x,y):
            through = Q[:dx]+p[:-1]+f+q[-2::-1]+Q[dy+1:]
            assert nx.is_simple_path(H,through)
            assert len(through)-1 >= D
            stats["plain bridges"] += 1
        records.append((V,x,y,p,q,a+40,U))
    assert nx.shortest_path_length(H,s,t) == D

    for use_s in [True,False]:
        J = H.copy()
        rows = []
        for j,(V,x,y,p,q,b,U) in enumerate(records):
            r = s if use_s else -7 - j%2
            J.add_edge(r,b)
            J.add_edge(r,b+3)
            W = U.copy()
            W.add_edges_from([(b,r),(b+3,r)])
            arm = q if use_s else p
            i = Q.index(arm[0])
            prefix = Q[:i] if not use_s else Q[i+1:][::-1]
            opts = []
            for f in nx.all_simple_paths(W,arm[-1],r):
                g = arm[:-1]+f
                path = prefix+g
                assert nx.is_simple_path(J,path)
                assert len(path)-1>=D
                opts.append(g)
                stats["labelled legs"] += 1
            rows.append(opts)
        for a,b in combinations(rows,2):
            for f,g in product(a,b):
                i,j = Q.index(f[0]),Q.index(g[0])
                seg = Q[i:j+1] if i<=j else Q[j:i+1][::-1]
                p = f[:0:-1]+seg+g[1:]
                if p[0]==p[-1]:
                    cycle(J,p)
                    stats["closed at one label"] += 1
                else:
                    assert nx.is_simple_path(J,p)
                    assert len(p)-1>=D and min(p[1:-1])>=0
                    # A fresh outside connector is disjoint from every choice.
                    K = J.copy()
                    K.add_edges_from([(p[-1],-11),(-11,p[0])])
                    cycle(K,p+[-11,p[0]])
                    stats["distinct labels on fixed exterior"] += 1


def block_pairs(G):
    blocks = list(nx.biconnected_components(G))
    T = nx.Graph()
    for k,C in enumerate(blocks, -len(blocks)):
        T.add_edges_from((k,x) for x in C)
    assert nx.is_tree(T)
    for r in [2,3]:
        for H in combinations(G,r):
            if any(len(set(H) & C)>1 for C in blocks):
                continue
            u,v = min(combinations(H,2), key=lambda p: nx.shortest_path_length(T,*p))
            for f in nx.all_simple_paths(G,u,v):
                assert set(f[1:-1]).isdisjoint(H)
                stats["chain routes avoid other labels"] += 1


def constants():
    for a in range(1,31):
        g = Fraction(1,a)
        for b in range(2,40):
            eta = g / b
            q = 101*a*b
            for d in [100*q,105*q+1,200*q+2]:
                w = 2*d//q+2
                assert g*(d-w)-w > (g-eta)*d
                stats["rational final margins"] += 1


if __name__ == "__main__":
    assert __debug__
    for G in nx.graph_atlas_g():
        if 2<=len(G)<=6 and nx.is_connected(G):
            block_pairs(G)
            if len(G)<=5:
                for _ in range(4):
                    physical_bridge(G)
    constants()
    for k,v in sorted(stats.items()):
        print(k,v)
    print("PASS. Geometric tests include graphs with dyadics. No limiting input is inferred.")
