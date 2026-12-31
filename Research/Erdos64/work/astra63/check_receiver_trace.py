"""Structural controls for sections 5-9 of combined_station_trace.

Requires NetworkX only for its connected graph atlas. The runs check the
hypotheses fed into the comparison, not the comparison theorem itself.
"""
from itertools import combinations
from math import gcd
import networkx as nx

def one_spare(D,x,y):
    assert x!=y and nx.is_connected(D)
    assert D.degree(x)>=2 and D.degree(y)>=2
    extras=[v for v,d in D.degree() if v not in (x,y) and d<3]
    assert len(extras)<=1 and all(D.degree(v)>=2 for v in extras)

def obstruction(W,leaf,other):
    # A part of W retained at just the second end is itself a forbidden
    # smaller one-defect graph after pruning the joint if it is a leaf.
    U=W.copy(); U.remove_node(leaf)
    assert len(U)>1 and nx.is_connected(U)
    if U.degree(other)==1: U.remove_node(other)
    return min(dict(U.degree()).values())>=2 and sum(d==2 for v,d in U.degree())<=1

def labels():
    counts=dict(spare=0, power=0, impossible=0, trimmed=0)
    for W in nx.graph_atlas_g():
        if not len(W) or len(W)>6 or not nx.is_connected(W): continue
        for t in (1,2):
            for xs in combinations(W,t):
                for v in W:
                    for u in W:
                        if any(d+int(w in xs)+int(w==v)+int(w==u)<3 for w,d in W.degree()): continue
                        D=W.copy()
                        if t==2:
                            D.add_edges_from((-1,z) for z in xs)
                            a=-1
                        else: a=xs[0]
                        if a==v:
                            counts['power']+=1
                            continue
                        trimmed=False
                        if D.degree(a)==1 or D.degree(v)==1:
                            y=a if D.degree(a)==1 else v
                            z,=D[y]
                            assert y==u
                            if z in (v,a):
                                assert t==1 and obstruction(D,y,z)
                                counts['impossible']+=1
                                continue
                            D.remove_node(y)
                            a,vv=(z,v) if y==a else (a,z)
                            trimmed=True
                        else: vv=v
                        one_spare(D,a,vv)
                        counts['trimmed' if trimmed else 'spare']+=1
    assert min(counts.values())>0
    return counts

def traces():
    count=0
    for m in range(3,121):
        H=2*m
        r=m//(m&-m)
        if r==1: continue
        P={pow(2,j,H) for j in range(H,2*H)}
        assert {2*x%H for x in P}==P
        for a in range(m):
            if gcd(a,r)==1:
                assert {x//2 for x in P}<={i*a%m for i in range(m)}
            subgroup={i*a%m for i in range(m)}
            assert {(x+j*(a+1))%m for x in subgroup for j in range(gcd(a,m))}==set(range(m))
            assert gcd(a,a+1)==1
        for g in range(1,m+1):
            if m%g: continue
            P0={pow(2,j,g) for j in range(H,2*H)}
            assert {x//2%g for x in P}==P0
            for x in range(2*g):
                if x%(2*g) in {z%(2*g) for z in P}:
                    assert x%g in P0 and x%2==0 and x//2%g in P0
                    count+=1
    return count

if __name__=='__main__':
    print('Two-label inputs',labels())
    print('Projected recurrent residues',traces())
