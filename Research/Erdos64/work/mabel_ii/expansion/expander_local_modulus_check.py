"""Independent finite checks for expander_local_modulus.md."""
from itertools import combinations, combinations_with_replacement
from math import gcd
import networkx as nx


def edge(u,v):
    return tuple(sorted((u,v)))


def paths(G,x,y):
    for Q in nx.all_simple_paths(G,x,y):
        yield [edge(a,b) for a,b in zip(Q,Q[1:])]


def naive():
    H = nx.Graph([(0,1),(0,3),(0,5),(1,2),(2,3),(3,4),(4,5)])
    M = list(paths(H,1,4))
    r = max(min(len(Q) for Q in M if edge(u,v) in Q) for u,v in H.edges)
    full = {len(Q) for Q in M}
    short = {p for p in full if p<=r}
    assert (r,short,full)==(3,{3},{3,5})
    assert gcd(*(p-3 for p in short))==0
    assert gcd(*(p-3 for p in full))==2
    return r,sorted(short),sorted(full)


def signed():
    # Four bits per edge, enough even after adding a pair and 2 on one link.
    cases = good = bad = 0
    for T in nx.graph_atlas_g():
        if len(T) not in (4,5,6) or nx.node_connectivity(T)<3:
            continue
        bits = {edge(a,b):1<<(4*i) for i,(a,b) in enumerate(T.edges)}
        for (a,b),h in bits.items():
            R = T.copy()
            R.remove_edge(a,b)
            choices = [sum(bits[e] for e in P) for P in paths(R,a,b)]
            sums = {i+j for i,j in combinations_with_replacement(choices,2)}
            for (u,v),k in bits.items():
                if {u,v}&{a,b}:
                    continue
                S = R.copy()
                S.remove_edge(u,v)
                protected = nx.edge_connectivity(S,u,v)>=2
                assert protected == any(w+2*k in sums for w in sums)
                good += protected
                bad += not protected
            cases+=1
    return cases,good,bad

def affordability():
    pairs = tests = 0
    for T in nx.graph_atlas_g():
        n = len(T)
        if not (2<=n<=6 and nx.is_connected(T)):
            continue
        for i,(u,v) in enumerate(T.edges):
            T[u][v]["weight"] = 1+(5*i+u+2*v)%8
        s = max(max(D.values()) for a,D in nx.all_pairs_dijkstra_path_length(T))
        for z in T:
            H = T.copy()
            H.remove_node(z)
            s = max(s,max(max(D.values()) for a,D in nx.all_pairs_dijkstra_path_length(H)))
        for a,b in combinations(T,2):
            cov = {}
            for P in paths(T,a,b):
                w = sum(T[u][v]["weight"] for u,v in P)
                for e in P:
                    cov[e] = min(w,cov.get(e,w))
            # The one-deletion argument pays this edge's own price in addition
            # to the price of its approaches, even when the edge is long.
            for (u,v),c in cov.items():
                assert c<=T[u][v]["weight"]+(s+2)*s
                tests += 1
            pairs += 1
    return pairs,tests


if __name__=="__main__":
    print("naive edge cover cutoff, short, full", *naive())
    print("rigid roots, signed positives, cuts", *signed())
    print("weighted terminal pairs and edges", *affordability())
    for s in range(2,500):
        d,R,P = 80*s,4*s*s,10**12*s**12
        assert max(20*d**5*R,R*((d+2)*d+2*d+1),R*(R+1)*(d+2)) < P-R
    print("cost budgets checked through 499")
