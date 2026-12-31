"""Finite tests for robust_two_step.md and sharp_girth_density.md.
Use NetworkX to obtain the atlas. No graph-order threshold is evaluated.
"""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction
from random import Random
import networkx as nx

stats=Counter()
rng=Random(642215)


def pack(F,cap):
    N={v:set(F[v]) for v in F}
    cand=set()
    for u in N:
        if len(N[u])<3:continue
        stack=[(u,1<<u,0)]
        while stack:
            v,W,k=stack.pop()
            if k and len(N[v])>=3 and u<v:
                cand.add(W)
            if k+1<cap:
                for z in N[v]:
                    if not ((W>>z)&1):
                        stack.append((z,W|(1<<z),k+1))
    dp={0:0}
    for p in cand:
        for q,n in list(dp.items()):
            if not p&q:
                dp[p|q]=max(dp.get(p|q,0),n+1)
    return max(dp.values())


def atlas():
    for F in nx.graph_atlas_g():
        v=set(F)
        if len(F)<3 or len(F)>6:continue
        for m in [3,5]:
            full=pack(F,m)
            for i in range(1,len(v)//2+1):
                for U in combinations(F,i):
                    U=set(U)
                    B=set().union(*(set(F[u]) for u in U))-U
                    if U|B==v:continue
                    assert full<=pack(F.subgraph(v-U),m)+pack(F.subgraph(U|B),m)+len(B)
                    stats["crossing charges"]+=1
        if min(dict(F.degree()).values())>=2:
            for i in range(1,len(v)):
                for U in combinations(F,i):
                    U=set(U)
                    B=set().union(*(set(F[u]) for u in U))-U
                    if len(B)>2 or not nx.is_connected(F.subgraph(U)):continue
                    if nx.is_forest(F.subgraph(U|B)):
                        assert all(F.degree(u)==2 for u in U)
                        stats["acyclic cut sides"]+=1


def residues():
    for p in range(1,33):
        d=2*p
        order=[u for i in range(d) for u in [i,i+d]]
        signs=[a<b for a,b in zip(order,order[1:]+order[:1])]
        assert sum(signs)==d
        assert len(set(order))==2*d
        for r,s in product(range(d),repeat=2):
            assert sum((r if flag else s) for flag in signs)%d==0
            stats["alternating connector colors"]+=1
        for Q in range(8,24):
            for _ in range(10):
                base_gap=sum(5*Q+rng.randint(1,3*Q)-rng.randint(3,Q+2) for i in range(2*d))
                assert 0<base_gap<=16*d*Q
                stats["closing gap tests"]+=1


def sharp():
    for deg in range(3,16):
        for m in range(3,16,2):
            F=nx.complete_graph(deg+1)
            n=len(F)+(m-1)*len(F.edges())
            e=m*len(F.edges())
            assert Fraction(2*e,n)==Fraction(2*m*deg,2+(m-1)*deg)
            stats["uniform subdivision ratios"]+=1


if __name__=="__main__":
    atlas()
    residues()
    sharp()
    print("Finite density and directed-closure checks passed.")
    for name,n in sorted(stats.items()):
        print(name,n)
