"""Finite local checks for radial_light_blocks.md."""
import networkx as nx
from itertools import combinations
from collections import Counter
rng = Counter()


def check_torso(T):
    if len(T) < 4 or min(dict(T.degree()).values()) < 3 or nx.node_connectivity(T)<3:
        return
    n = len(T)
    edges = [frozenset(e) for e in T.edges]
    cuts = []
    for i in range(2,n-1):
        for S in combinations(T,i):
            if 0 not in S:
                continue
            out = [p for p in edges if len(set(S)&p)==1]
            if len(out)==3:
                cuts.append(set(out))
    for marker in edges:
        legal = {e for e in edges if e&marker}
        for cut in cuts:
            if marker in cut:
                legal.update(cut)
        degrees = Counter(v for e in legal for v in e)
        assert all(d <= 2 for v,d in degrees.items() if v not in marker)
        rng["torso_pairs"]+=1


def check_blocks(G):
    if not G or not nx.is_connected(G):
        return
    arts = set(nx.articulation_points(G))
    bad = []
    for B in nx.biconnected_components(G):
        H=G.subgraph(B)
        if sum(d>2 for _,d in H.degree())>2:
            return
        if len(B)==4 and H.number_of_edges()==5 and B&arts=={u for u,d in H.degree() if d==2}:
            bad.append(B)
    if len(bad)>1:
        rng["excluded"]+=1
        return
    low = sum(d<=2 for _,d in G.degree())
    assert len(G)<=30*low
    rng["block_graphs"]+=1


def check_diamond():
    for w in range(2,38):
        for a in range(1,w):
            for b in range(1,w):
                T = nx.Graph()
                T.add_weighted_edges_from([(0,1,w),(0,2,a),(1,2,w-a),
                                           (0,3,b),(1,3,w-b)])
                for x, y in combinations(T, 2):
                    if (x,y)==(0,1):
                        continue
                    prices={sum(T[i][j]["weight"] for i,j in zip(p,p[1:]))
                            for p in nx.all_simple_paths(T,x,y)}
                    assert any(0<abs(s-t)<2*w for s,t in combinations(prices,2))
                    rng["gate_prices"]+=1


def examples():
    for k in range(2,15):
        T=nx.Graph()
        for m in range(k):
            a,b,c,d=4*m,4*m+1,4*m+2,4*m+3
            T.add_edges_from([(a,b),(a,c),(a,d),(b,c),(b,d)])
            if m:
                T.add_edge(c,c-3)
        check_blocks(T)
        assert sum(d<=2 for _,d in T.degree())==2
        # Every block contributes a low if only one of its two strands
        # can be spent as the attachment pair of an internal block.
        for m in range(1,k):
            T.add_edge(4*m,4*k+m)
        check_blocks(T)


for graph in nx.graph_atlas_g():
    check_torso(graph)
    check_blocks(graph)
examples()
check_diamond()
print("PASS  ordered bands, diamond prices and block counts")
print("  ".join("%s=%s"%x for x in rng.items()))
