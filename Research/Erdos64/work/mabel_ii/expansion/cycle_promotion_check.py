"""Actual simple cycles after bin joins; small-size analogues of cycle_promotion."""
from random import Random
from collections import Counter
from fractions import Fraction as F
import networkx as nx

cnt=Counter()
rng=Random(640048)


def run(occ):
    G=nx.Graph()
    # Some cycles revisited three times. All cut arcs are short.
    H=60
    n={u:H if occ.count(u)==1 else 4*H*occ.count(u) for u in set(occ)}
    for v,N in n.items():
        nx.add_cycle(G,[(v,i) for i in range(3*N)])
    orig=set(frozenset(e) for e in G.edges)
    ends=[]
    for z,v in enumerate(occ):
        i=occ[:z].count(v)*12*H+rng.randrange(H)
        j=i+rng.randint(1,12)
        G.remove_edges_from([((v,a),(v,a+1)) for a in range(i,j)])
        ends.append(((v,i),(v,j)) if rng.randrange(2) else ((v,j),(v,i)))
    for k,(a,b) in enumerate(ends):
        x=ends[(k+1)%len(ends)][0]
        assert x[0]!=b[0]
        G.add_edge(b,x)
    G.remove_nodes_from(list(nx.isolates(G)))
    assert all(G.degree(v)==2 for v in G)
    kept=0
    for sites in nx.connected_components(G):
        J=G.subgraph(sites)
        intact=0
        for v,N in n.items():
            for i in range(0,3*N,3):
                if all(J.has_edge((v,k),(v,(k+1)%(3*N))) for k in range(i,i+3)):
                    intact+=1
        assert intact>3*H//2
        kept+=intact
        cnt["simple output circuits"]+=1
    assert kept>=sum(n.values())-6*len(occ)
    cnt["disjoint bin operations"]+=1
    cnt["intact three-edge marks"]+=kept


if __name__=='__main__':
    for L in ([0,1],[0,1,2],[0,1,0,2],[0,1,0,2,0,3],[0,1,2,3,0,4,2,5]):
        for _ in range(36):
            run(L)
    assert F(3,100)+F(4*10**5*200**2*24*3**5,10**20)<F(1,4)
    for d in range(501,572):
        delta=F(d,1000)
        lam=delta+(4-7*delta)/8
        assert delta+lam<F(8,7)
        for t in range(100):
            if lam<F(1,2):
                break
            nxt=F(5,3)*(delta+lam)-F(4,3)+(4-7*delta)/12
            assert nxt<lam
            lam=nxt
            cnt['strict preliminary renewals']+=1
        assert lam<F(1,2)
    for k,v in sorted(cnt.items()):
        print(k,v)
