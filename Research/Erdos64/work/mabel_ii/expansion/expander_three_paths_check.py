"""Finite checks for expander_three_paths.md."""
from itertools import combinations
from random import Random
import networkx as nx


def frames():
    rng=Random(5041049)
    tests=words=0
    for G in nx.graph_atlas_g():
        if len(G)<5 or len(G)>6 or min(dict(G.degree()).values())<3 or nx.node_connectivity(G)<3:
            continue
        for r in range(2,len(G)-2):
            for U in combinations(G,r):
                K=G.subgraph(U)
                if not nx.is_connected(K):continue
                labels=sorted({w for v in K for w in G[v]}-set(U))
                assert len(labels)>=3
                for part in range(1,1<<(len(labels)-1)):
                    H=nx.Graph(K)
                    for j,b in enumerate(labels):
                        H.add_edges_from([(-1-((part>>j)&1),x) for x in G[b] if x in U])
                    edges=list(K.edges)
                    weights={frozenset(e):rng.randint(1,1000) for e in edges}
                    def walk(P):
                        return {frozenset(e) for e in zip(P,P[1:]) if min(e)>=0}
                    options = [walk(P) for P in nx.all_simple_paths(H,-1,-2)]
                    for a,b in combinations(U,2):
                        for P in nx.all_simple_paths(K,a,b):
                            E=walk(P)
                            maxhit=max(sum(weights[e] for e in E&F) for F in options)
                            assert 15*maxhit>=sum(weights[e] for e in E)
                            words+=1
                    tests+=1
    return tests,words


def fans():
    tests=0
    for U in combinations(range(6),3):
        for V in combinations(range(6),3):
            c={x:i for i,x in enumerate(U)}
            left=set(range(3))-{c[x] for x in V if x in c}
            for x in V:
                if x not in c:
                    c[x]=left.pop()
            assert len({c[x] for x in U})==len({c[x] for x in V})==3
            tests+=1
    return tests

def tree_control():
    # Three disjoint paths can have length approaching the maximum in a tree.
    # No use of that tree is made in the positive test.
    G=nx.Graph()
    for i in range(3):
        nx.add_path(G,[(i,j) for j in range(-30,31)])
        G.add_edge((i,0),'x')
    assert nx.diameter(G)==62
    assert 15*62<16*60
    return nx.diameter(G),60


if __name__=="__main__":
    print("boundary bipartitions, weighted path words",*frames())
    print("pairs of fan target triples",fans())
    print("tree control diameter and three path lengths",*tree_control())
