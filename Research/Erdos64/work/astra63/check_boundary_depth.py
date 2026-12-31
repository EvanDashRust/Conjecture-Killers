"""Finite controls for the internal path bound with many repeated labels."""
from itertools import combinations
from random import Random
import networkx as nx


def test(g,S,rng):
    W=set(g)-set(S)
    B={x for x in W if any(y in S for y in g[x])}
    h=g.subgraph(W).copy()
    h.add_nodes_from((-1,-2,-3))
    h.add_edges_from(combinations((-1,-2,-3),2))
    h.add_edges_from((x,y) for x in B for y in (-1,-2,-3))
    assert len(h)>=4 and nx.node_connectivity(h)>=3
    weights={frozenset(e):rng.randint(1,30) for e in g.edges}
    def cost(p):
        return sum(weights[frozenset(e)] for e in zip(p,p[1:]))
    b=0
    for a,c in combinations(sorted(S),2):
        for p in nx.all_simple_paths(g.subgraph(W|{a,c}),a,c):
            if len(p)>2:
                b=max(b,cost(p))
    assert b
    single=0
    for a,c in combinations(sorted(W),2):
        for p in nx.all_simple_paths(g.subgraph(W),a,c):
            w=cost(p)
            assert w<=15*b
            if a in B and c in B:
                assert w<=2*b
                single+=int(len((set(g[a])|set(g[c]))&S)==1)
    return int(single!=0)


def main():
    rng=Random(32014)
    count=repeated=0
    for k in range(1,7):
        for _ in range(120):
            r=rng.randrange(3,9)
            S=set(range(k,k+r))
            g=nx.Graph()
            g.add_nodes_from(range(k+r))
            g.add_edges_from(combinations(sorted(S),2))
            for i in range(1,k):
                g.add_edge(i,rng.randrange(i))
            g.add_edges_from((a,b) for a,b in combinations(range(k),2)
                             if rng.random()<.3)
            for z in sorted(S):
                g.add_edge(z,rng.randrange(k))
            for i in range(k):
                while g.degree(i)<3:
                    g.add_edge(i,rng.choice(sorted(S-set(g[i]))))
            if nx.node_connectivity(g)<3:
                continue
            count+=1
            repeated+=test(g,S,rng)
    print("weighted regions",count,"including inner paths with same sole label",repeated)
    assert count>400 and repeated>50


if __name__=="__main__":
    main()
