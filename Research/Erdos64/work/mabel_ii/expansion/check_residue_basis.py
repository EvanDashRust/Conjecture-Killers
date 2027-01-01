"""Checks on actual substitution paths and the ranks of residue_basis.md.
These fixtures need not satisfy the separate minimum or dyadic assumptions.
"""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng=Random(171785)
stats=Counter()


class Span:
    def __init__(self):
        self.piv={}
        self.chosen=[]
    def add(self,x):
        v=x
        while v:
            i=v.bit_length()-1
            if i not in self.piv:
                self.piv[i]=v
                self.chosen.append(x)
                return True
            v ^= self.piv[i]
        return False
    def __len__(self):
        return len(self.piv)


def key(x,y):
    return (x,y) if x<y else (y,x)


def exercise(h,r):
    b=2*h+2*r+2
    G=nx.Graph()
    def node():
        i=len(G)
        G.add_node(i)
        return i
    def path(V):
        nx.add_path(G,V)
        return V
    # The separate triangles do not share even their end sites.
    body=[]
    bypass=[]
    for j in range(2):
        parts=[]
        for i in range(b):
            x,y,z=node(),node(),node()
            path([x,y,z,x])
            if i:path([parts[-1][-1],x])
            parts.append([x,y,z])
        body.append(parts)
        bypass.append(path([parts[0][0],node(),parts[-1][-1]]))
    a0,a1=body[0][0][0],body[1][0][0]
    b0,b1=body[0][-1][-1],body[1][-1][-1]
    outer=[(path([b0,node(),a1]),path([b0,node(),node(),a1])),
           (path([b1,node(),a0]),path([b1,node(),node(),a0]))]
    assert nx.is_biconnected(G)
    R=len(G.edges)-len(G)+1
    names={key(x,y):1<<k for k,(x,y) in enumerate(G.edges)}
    def vector(W,cycle=False):
        assert nx.is_simple_path(G,W)
        v=0
        for x,y in zip(W,W[1:]+W[:int(cycle)]):
            v^=names[key(x,y)]
        assert v.bit_count()==len(W)-1+int(cycle)
        return v
    def route(i,S):
        return [x for k,P in enumerate(body[i]) for x in (P if k in S else P[::2])]
    deltas=[]
    for i in range(2):
        mask=vector(route(i,set()))
        diff=[vector(route(i,{k}))^mask for k in range(b)]
        assert all(x.bit_count()==3 for x in diff)
        deltas.append(diff)
    families={(m,a):Span() for m in range(1,h+1) for a in range(m)}
    for i in range(2):
        ends=[bypass[i][::-1]]
        other=[bypass[1-i]]+[route(1-i,set())]+[route(1-i,{j}) for j in range(b)]
        for M in other:
            for first,last in product(outer[i],outer[1-i]):
                ends.append(first[:-1]+M+last[1:])
        for outside in ends:
            base=vector(route(i,set())+outside[1:-1],True)
            for q in range(r,b-r+1):
                C=set(range(q))
                v=base
                for k in C:v^=deltas[i][k]
                assert v==vector(route(i,C)+outside[1:-1],True)
                change=set(range(r))|set(range(q,q+r))
                if outside==ends[0]:
                    for w in range(1<<(2*r)):
                        mask={j for k,j in enumerate(sorted(change)) if w>>k&1}
                        z=vector(route(i,C^mask)+outside[1:-1],True)
                        assert z.bit_count()==v.bit_count()+len(mask-C)-len(mask&C)
                        stats["physical adjustments"]+=1
                vv=[v]+[v^deltas[i][j]^deltas[i][k] for j,k in
                       [(j,q) for j in range(q)]+[(0,k) for k in range(q+1,b)]]
                assert len(vv)==b
                for row in vv:
                    assert row.bit_count()==base.bit_count()+q
                    for m in range(1,h+1):
                        a=row.bit_count()%m
                        families[m,a].add(row)
                    stats["cycle vectors"]+=1
    for (m,a),L in families.items():
        even=not (m%2 or a%2)
        assert len(L)==R-int(even)
        if even:assert all(v.bit_count()%2==0 for v in L.piv.values())
        stats["parity constrained" if even else "full rank"]+=1
    pools=list(families)
    for _ in range(120):
        fixed=[rng.choice(pools) for i in range(R-1)]
        if _%2:
            fixed.append(rng.choice([t for t in pools if t[0]%2 or t[1]%2]))
        else:
            fixed=[(2,0)]*(R-1)
        C=Span()
        for m,a in fixed:
            assert any(C.add(x) for x in families[m,a].chosen)
            assert C.chosen[-1].bit_count()%m==a
        assert len(C)==len(fixed)
        stats["mixed bases"]+=1
    stats["fixture graphs"]+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    for h,r in [(2,1),(3,2),(5,2),(7,3)]:exercise(h,r)
    for k,x in sorted(stats.items()):print(k,x)
    print("PASS")
