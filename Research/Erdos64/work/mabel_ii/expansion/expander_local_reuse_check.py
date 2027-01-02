"""Finite checks for stage-by-stage release of earlier paid positions.

Run python -B expander_local_reuse_check.py. These are cut and ledger
checks, not applications of the comparison theorems to the sample graphs.
"""
from random import Random

import networkx as nx


def forests():
    rng=Random(316002)
    tests=0
    releases=0
    for run in range(8):
        h=20
        A=set(range(h))
        G=nx.complete_graph(h)
        depth=rng.randrange(4,7)
        layers=[A]
        for d in range(depth):
            new=set()
            for x in sorted(layers[-1]):
                for _ in range(rng.randint(1,3)):
                    v=len(G)
                    G.add_edge(x,v)
                    new.add(v)
            layers.append(new)
        payments=set()
        permanent=set()
        blocked=set()
        retired=set()
        records=[]
        for d in range(depth-1,0,-1):
            U=set().union(*layers[:d+1])
            Z=set(rng.sample(sorted(layers[d+1]),len(layers[d+1])//6))
            Q=layers[d]
            S=set(rng.sample(range(h),h//2))
            F=permanent|blocked
            assert not U&F
            # Verify the backward step before using this new support.
            live=G.subgraph(set(G)-F)
            for paid,q,z,s in records[::-1]:
                assert len(U&s)>=h//2
                reachable=set(nx.node_connected_component(live,min(s)))
                assert not reachable&(q|z|paid)
                tests+=1
            V=layers[d+1]-Z-permanent
            assert not V&(payments|retired|Q)
            # Every one of V can be charged by a first-hit approach.
            for v in V:
                assert set(G[v])&Q
            fresh=G.subgraph(set(G)-(Q|Z))
            assert not set(nx.node_connected_component(fresh,min(S)))&V
            records.append((V,Q,Z,S))
            old=len(payments)-len(blocked)
            charges=blocked&V
            releases+=len(charges)
            retired|=charges
            payments|=V-charges
            permanent|=Z
            blocked=(blocked-charges)|Q
            assert len(payments)-len(blocked)==old+len(V)-len(Q)
            assert payments<=layers[-1]
    return tests,releases


def schedule():
    rng=Random(61983)
    steps=0
    amount=0
    for g0 in (40,80,160,320):
        for _ in range(50):
            budget=500000
            active=paid=mass=0
            while True:
                g=rng.randrange(g0,2*g0)
                lengths=[g*rng.randrange(1,7) for i in range(8)]
                m=sum(lengths)
                q=sum(x//g+1 for x in lengths)
                contacts=m//4
                history=rng.randrange(m//40)
                releases=rng.randint(0,min(active,contacts-history))
                if paid+contacts-history-releases>budget:
                    break
                old=paid-active
                paid+=contacts-history-releases
                active+=q-releases
                mass+=m
                assert paid-active>=old+m//8
                assert mass<=8*budget
                assert active<=2*mass/g0
                steps+=1
                amount+=releases
    return steps,amount


if __name__=="__main__":
    print("backward cut tests and released vertices",*forests())
    print("paying stages and zero retirements",*schedule())
