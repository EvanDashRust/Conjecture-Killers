"""Check through-core projections and the angular price choices."""
from collections import Counter
from itertools import combinations
from math import isqrt
import random

import networkx as nx

rng=random.Random(711)
C=Counter()


def owners():
    for n in range(1,9):
        for _ in range(30):
            W=nx.path_graph(n)
            for u,v in combinations(range(n),2):
                if rng.random()<.14: W.add_edge(u,v)
            labels=list(range(15,15+rng.randrange(2,6)))
            feet={}
            for i in labels:
                feet[i]=set(rng.sample(range(n),rng.randint(1,min(3,n))))
            H=nx.Graph()
            price=0
            for a,b in combinations(labels,2):
                X=W.copy()
                for x in [a,b]:
                    X.add_edges_from((x,v) for v in feet[x])
                for p in nx.all_simple_paths(X,a,b):
                    nx.add_path(H,[-1]+p[1:-1]+[-1])
                    price=max(price,len(p)-1)
                    C["proper owner transits"]+=1
            U=H.copy()
            U.remove_node(-1)
            for J in nx.connected_components(U):
                if len(J)==1:continue
                G=H.subgraph(J|{-1})
                assert nx.is_biconnected(G)
                for cyc in nx.simple_cycles(G):
                    if -1 in cyc:
                        assert len(cyc)<=2*price
                        j=cyc.index(-1)
                        x,y=cyc[j-1],cyc[(j+1)%len(cyc)]
                        if any({x,y}<=feet[a] for a in labels):
                            C["same-label cycle alternatives"]+=1
                    else:
                        assert len(cyc)<=4*price
                    C["projected cycles"]+=1


def scale():
    for j in range(60,320):
        D=2**j
        W=2**isqrt(j)
        R=100*W
        k=10*R+10
        B=D//((k+1)*j*j)
        H=isqrt(B)
        T=H//j
        assert H*(1+T)<=B
        assert H*(1+T)+1+16*T*T<D//100
        assert 2*k*B*(10*(j+1))<D//2
        for _ in range(20):
            power=D//8
            end=51*D//100
            base=rng.randrange(1,D//60)
            hit=end+power-base-4*W+rng.randint(-W,W)
            cost=rng.randint(1,W)
            need=power-(base+hit-end+cost)
            assert 2*W<=need<=5*W
            assert end+D//12<hit<D
            assert base+need+hit-end+cost==power
            C["angular reserve payments"]+=1
        C["block scale margins"]+=1


if __name__=="__main__":
    owners()
    scale()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
