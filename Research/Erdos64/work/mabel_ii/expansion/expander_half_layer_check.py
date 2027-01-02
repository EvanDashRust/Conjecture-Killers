"""Finite checks of both choices in expander_half_layer.md."""
from itertools import combinations
from math import comb
import networkx as nx


def edges(P):
    return {frozenset((u,v)) for u,v in zip(P,P[1:])}


def proper():
    tests = alternates = 0
    for G in nx.graph_atlas_g():
        if not 3<=len(G)<=6 or not nx.is_connected(G):
            continue
        for x,y in combinations(G,2):
            for U in nx.connected_components(G.subgraph(set(G)-{x,y})):
                H=G.subgraph(U|{x,y})
                choices=[list(P) for P in nx.all_simple_paths(H,x,y) if len(P)>2]
                endpoint_sets={}
                all_used=set()
                for P in choices:
                    E=edges(P)
                    all_used.update(E)
                    for key in ((x,P[1]),(P[-2],y)):
                        endpoint_sets.setdefault(key,set()).update(E)
                for P in choices:
                    remaining=all_used-edges(P)
                    A=endpoint_sets[x,P[1]]
                    B=endpoint_sets[P[-2],y]
                    assert remaining<=A|B
                    tests+=1
                    alternates+=len(remaining)
    return tests,alternates


def representative():
    # Inclusion-minimal opposite-track families, including unequal set sizes.
    cases = seqs = conflicts = 0
    for graph in nx.graph_atlas_g():
        if not 4<=len(graph)<=6 or not nx.is_connected(graph):
            continue
        for u,v in combinations(graph,2):
            for d in (2,3):
                R=sorted({frozenset(P) for P in nx.all_simple_paths(graph,u,v,cutoff=d)},
                         key=lambda S:(-len(S),tuple(sorted(S))))
                if not R:
                    continue
                cuts=[set(C) for k in range(min(d+2,len(graph)-2)+1)
                      for C in combinations(set(graph)-{u,v},k)]
                possible=[C for C in cuts if any(C.isdisjoint(B) for B in R)]
                witnesses=[]
                for B in R[:]:
                    own=[C for C in possible if C.isdisjoint(B) and
                         all(C&E for E in R if E!=B)]
                    if not own:
                        R.remove(B)
                    else:
                        witnesses.append((B,own[0]))
                assert all(any(B.isdisjoint(C) for B in R) for C in possible)
                assert len(R)<=comb(2*d+3,d+1)
                for (B,H),(D,W) in combinations(witnesses,2):
                    assert B&W and D&H and B.isdisjoint(H) and D.isdisjoint(W)
                    conflicts+=1
                seqs+=len(witnesses)
                cases+=1
    return cases,seqs,conflicts


def pricing():
    tests=0
    for d in range(20):
        b=d+4
        for k in range(1,1+d+1):
            root=1+(k+2)*sum((b+2)*2*6**i for i in range(k-1))
            assert root<=2*k*(b+2)*6**k
            tests+=1
    return tests


if __name__=="__main__":
    print("trial paths, other edges charged",*proper())
    print("opposite lists, private tests, permutations excluded",*representative())
    print("history budgets",pricing())
