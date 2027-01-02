"""Run python -B shared_clock_chords_check.py with NetworkX."""
from itertools import combinations,product
from math import log
from random import Random
import networkx as nx


rng=Random(863001)


def arithmetic():
    tests=0
    # Differences of the two directed one-jump prices.
    for x,y,p,q in product(range(-15,16),range(-15,16),range(1,9),range(1,9)):
        if x+p-y-q==0 and y+p-x-q==0:
            assert x==y and p==q
            if x>0:
                assert p+q+y-x==2*p
            tests+=1
    for a,b,c in combinations(range(40),3):
        for p in range(1,9):
            assert any(2*(y-x-p)!=0 for x,y in [(a,b),(b,c),(a,c)])
            tests+=1
    return tests


def separators():
    tests=0
    for n in range(6,120):
        gamma=1+1/log(2*n)
        for a in range(1,n//2):
            for t in range(2,min(15,n-2*a+1)):
                b=n-a-t
                if t<2+a/(8*log(2*n)):
                    assert (a+t-2)**gamma+(b+t-2)**gamma<(n-2)**gamma
                tests+=1
    return tests


def splits():
    tests=0
    for _ in range(16):
        H=nx.complete_graph(rng.randrange(5,9))
        K=nx.Graph()
        tips={}
        for v in H:
            places = sorted({rng.randint(0,5) for j in H[v]})
            for i,u in enumerate(H[v]):
                tips[v,u]=places[i] if i<len(places) else rng.choice(places)
            nx.add_path(K,[(v,j) for j in places])
        for a,b in H.edges:
            K.add_edge((a,tips[a,b]),(b,tips[b,a]))
        for u in list(K):
            if K.degree(u)==2:
                a,b=tuple(K[u])
                assert not K.has_edge(a,b)
                K.remove_node(u)
                K.add_edge(a,b)
        assert min(dict(K.degree).values())>=3
        assert set(a for a,b in K)==set(H)
        assert nx.node_connectivity(K)>=3
        for j in range(120):
            G=K.copy()
            losses=rng.randrange(3)
            G.remove_nodes_from(rng.sample(sorted(G),losses))
            G.remove_edges_from(rng.sample(sorted(G.edges),2-losses))
            assert nx.is_connected(G)
            tests+=1
    return tests


if __name__=="__main__":
    print("Small contact comparisons",arithmetic())
    print("Robust separator inequalities",separators())
    print("Mixed failures in split graphs",splits())
