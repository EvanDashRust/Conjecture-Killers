"""Finite controls for the algebra of distance and terminal tree charging."""
from collections import Counter
import random

import networkx as nx

C=Counter()
rng=random.Random(70361)


def edge(a,b):
    return frozenset((a,b))


def toggle(E,path):
    for u,v in zip(path,path[1:]):
        E.symmetric_difference_update([edge(u,v)])


def nearest(H,P):
    hits={}
    for u,trail in nx.multi_source_dijkstra_path(H,P).items():
        hits[u]=(len(trail)-1,trail[::-1])
    return hits


def unions(G,H,P,Q,Y,r):
    E=set()
    toggle(E,P)
    hits=nearest(H,P)
    taken=0
    runs=[]
    J=0
    for i,v in enumerate(Q):
        if v in Y:
            if J<i:runs.append((J,i-1))
            J=i+1
    runs.append((J,len(Q)-1))
    last=0
    for i,j in runs:
        clip=[h for h in range(i,j+1) if Q[h] in hits and hits[Q[h]][0]<=10*r]
        if not clip:continue
        a,b=clip[0],clip[-1]
        t=hits[Q[a]][1]
        w=hits[Q[b]][1]
        l=P.index(t[-1]);m=P.index(w[-1])
        seg=P[min(l,m):max(l,m)+1]
        assert len(seg)-1<=b-a+20*r
        for part in [Q[last:a+1],t,w,seg]:toggle(E,part)
        taken+=len(seg)-1+len(t)+len(w)-2
        last=b
        C["interval replacements"]+=1
    toggle(E,Q[last:])
    assert len(P)-1<=len(E)+taken
    parity=Counter(u for e in E for u in e)
    assert all(t%2==0 for t in parity.values())
    T=nx.Graph([tuple(q) for q in E])
    cycles=[]
    while T.number_of_edges():
        cyc=nx.find_cycle(T)
        T.remove_edges_from(cyc)
        cycles.append({edge(u,v) for u,v in cyc})
    for path in [P,Q]:
        for i in range(0,len(path)-r,r):
            steps={edge(u,v) for u,v in zip(path[i:i+r],path[i+1:i+r+1])}
            if steps<=E and all(parity[u]==2 for u in path[i+1:i+r]):
                assert sum(steps<=cyc for cyc in cycles)==1
                C["indivisible cycle windows"]+=1
    C["even edge remainders"]+=1


def examples():
    for n in range(140,310,5):
        for _ in range(3):
            G=nx.path_graph(n+1);Y=set()
            for i in range(10):
                a=rng.randrange(n)
                b=rng.randrange(a+1,n+1)
                interior=[(i,j) for j in range(rng.randrange(1,40))]
                nx.add_path(G,[a]+interior+[b])
                if rng.randrange(5): Y.add(rng.choice(interior))
            H=G.copy();H.remove_nodes_from(Y)
            P=nx.shortest_path(H,0,n)
            Q=nx.shortest_path(G,0,n)
            unions(G,H,P,Q,Y,2)


def trees():
    for n in range(4,24):
        T=nx.Graph()
        for h in range(1,n):T.add_edge(h,rng.randrange(h))
        S=[u for u,v in T.degree if v==1]
        if n>4:S+=rng.sample([u for u in T if u not in S],1)
        Z=T.copy();Z.add_edges_from(("y",p) for p in S)
        assert nx.is_biconnected(Z)
        C["two-tree connectivity tests"]+=1
        for j in range(15):
            row=set()
            chosen=[s for s in S if rng.randrange(2)]
            if len(chosen)%2:chosen.pop()
            for a,b in zip(chosen[::2],chosen[1::2]):
                toggle(row,nx.shortest_path(T,a,b))
                toggle(row,[a,"y",b])
            degrees=Counter(u for e in row for u in e)
            assert not any(d%2 for d in degrees.values())
            C["physical tree joins"]+=1


if __name__=="__main__":
    examples()
    trees()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
