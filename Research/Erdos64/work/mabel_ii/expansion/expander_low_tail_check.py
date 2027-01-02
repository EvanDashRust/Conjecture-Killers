"""Finite checks for exposed interiors, parity and block charging.

Use python -B expander_low_tail_check.py. The fixtures test graph
identities independent of any hypotheses about a growing minimum.
"""
from itertools import combinations
from random import Random

import networkx as nx


def rank(rows):
    basis={}
    for row in rows:
        x=set(row)
        while x:
            p=max(x)
            if p not in basis:
                basis[p]=x
                break
            x^=basis[p]
    return len(basis)


def parity():
    rng=Random(450522)
    count=rows=0
    for n in range(5,30):
        X=nx.cycle_graph(n)
        labels=[n+i for i in range(rng.randint(1,5))]
        arms={}
        for v in range(n):
            y=rng.choice(labels)
            start=100*v+100
            route=[v]+list(range(start,start+rng.randrange(1,7)))+[y]
            nx.add_path(X,route)
            arms[v]=route
        projected=[]
        for c in nx.cycle_basis(X):
            edges={frozenset((x,y)) for x,y in zip(c,c[1:]+c[:1])}
            projected.append({v for v,p in arms.items() if frozenset(p[:2]) in edges})
        r=rank(projected)
        assert r==n-len({p[-1] for p in arms.values()})
        rows+=r
        for i,j in combinations(range(n),2):
            if arms[i][-1]==arms[j][-1]:
                assert rank(projected+[{i,j}])==r
                count+=1
    print("paired label tests and simultaneous rank",count,rows)


def sealed():
    rng=Random(587271)
    checks=hits=0
    # A connected core carries the surviving terminals. Ordinary attachments
    # are restored at their true boundaries, which may be high sites.
    for t in range(20):
        h=50
        A=set(range(h))
        X=nx.complete_graph(h)
        layers=[A]
        for depth in range(4):
            layer=set()
            for u in sorted(layers[-1]):
                for _ in range(rng.randint(1,3)):
                    v=len(X)
                    layer.add(v)
                    X.add_edge(u,v)
            layers.append(layer)
        low={x for x in X if X.degree(x)<3}
        R=set(X)
        F=set()
        potential=0
        for depth in range(4,0,-1):
            O=layers[depth]&R
            if depth==1:
                O={x for x in O if next(y for y in X[x] if y in A)<4}
            Q=set(nx.node_boundary(X.subgraph(R),O))
            old_bill=len((F|low)&O)
            hits+=len(F&O)
            R-=O
            F=(F-O)|Q
            assert all(set(X[v])<=R for v in R-F)
            p=len(low-R)-len(F)
            assert p-potential>=old_bill-len(Q)
            potential=p
            giant=max(nx.connected_components(X.subgraph(set(X)-F)),key=lambda v:len(v&A))
            assert giant<=R and len(giant&A)>len(A)//2
            checks+=1
    print("seal and giant checks, prior barriers removed",checks,hits)


def projections():
    rng=Random(461802)
    controls=0
    for n in range(6,20):
        B=nx.cycle_graph(n)
        T={0,n//2}
        P=B.copy()
        joint={u:u for u in B}
        for i in range(n):
            for j in range(rng.randrange(1,6)):
                v=len(P)
                parent=i if j==0 else v-1
                P.add_edge(parent,v)
                joint[v]=i
        left=set(range(n//2+1))
        allowed={v for v in P if joint[v] in left}
        for i in sorted(set(P)-allowed):
            if i in B:
                continue
            path=nx.shortest_path(P,i,joint[i])
            assert set(path).isdisjoint(allowed)
            assert set(path).isdisjoint(T)
            controls+=1
    print("private group projections",controls)


if __name__=="__main__":
    parity()
    sealed()
    projections()
