"""Exact two-seam attachments across the single twist in a heptagonal-cap ring."""

from collections import Counter
from itertools import combinations,product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from odd_gate_hex_ring import physical,census,menu


def host(c,cap,span,i,j,first,swapped):
    t=len(c)-1
    assert 1<=i<j<=t and first in (1,3)
    g=physical(c,span,cap,None)
    # On a length-three side s...t the spare seam is its middle edge.
    # Vertex labels of its tips start after all seams and the cap interiors.
    def sockets(k):
        s=2*(t+1)+cap-4+2*(k-1)
        assert {s+1,2*k+1}==g[s]
        return s,s+1
    a,b=sockets(i); u,v=sockets(j)
    if swapped:
        u,v=v,u
    def arm(u,v,length):
        for _ in range(1,length):
            w=len(g);g.append({u});g[u].add(w);u=w
        assert v not in g[u] and u!=v
        g[u].add(v);g[v].add(u)
    arm(a,u,first);arm(b,v,4-first)
    assert all(len(ns) in (2,3) for ns in g)
    return g


def attach_cap_seam(g,t,span,k,reverse):
    # Both new vertices lie on the middle edge of the length-three F side.
    # The interior of the chosen cap arc has labels 2*(t+1)..+span-2.
    assert 0<=k<span-2
    base=2*(t+1)+k
    a,b=base,base+1
    n=len(g);x,y=n-2,n-1
    assert b in g[a] and y in g[x]
    image=list(range(n-2))+([b,a] if reverse else [a,b])
    h=[set() for _ in range(n-2)]
    for u,row in enumerate(g):
        for v in row:
            assert image[u]!=image[v]
            h[image[u]].add(image[v])
    assert all(len(row) in (2,3) for row in h)
    return h


def main():
    totals=Counter()
    zero_exceptions=[]
    for t in range(2,10):
        for c in product((0,1),repeat=t+1):
            for cap in (5,7):
                for a in range(1,cap-2):
                    if (t+a+sum(c))%2:
                        continue
                    bank=menu(c,a,None)
                    if any(bank>>d&1 for d in (4,8,16,32,64)):
                        continue
                    canonical=(t in (3,7) and ((a==3 and all(c)) or
                               (a==4 and c[0]==c[-1]==1 and c.count(0)==1)))
                    if not canonical:
                        zero_exceptions.append((c,cap,a))
            if (1+t+sum(c))%2:
                continue
            bank=menu(c,1,None)
            assert any(bank>>d&1 for d in (4,8,16,32,64)),(t,c)
            totals[t]+=1
    print('every bare even cap-1 word hit',dict(totals))
    residual=[]
    three_seam=Counter()
    for c,cap,a in zero_exceptions:
        t=len(c)-1
        for i,j in combinations(range(1,t+1),2):
            for first,swapped in product((1,3),(False,True)):
                g=host(c,cap,a,i,j,first,swapped)
                lens=census(g)
                dyadic=tuple(sorted(k for k in lens if k&(k-1)==0))
                assert dyadic,(c,cap,a,i,j,first,swapped)
                residual.append((t,i,j,first,swapped,dyadic))
                for k,reverse in product(range(a-2),(False,True)):
                    extra=census(attach_cap_seam(g,t,a,k,reverse))
                    found=tuple(sorted(z for z in extra if z&(z-1)==0))
                    assert found,(c,cap,a,i,j,first,swapped,k,reverse)
                    three_seam[found]+=1
    print('small noncanonical bare exceptions',zero_exceptions,'physical residuals',residual)
    print('physical noncanonical cap--F third seams',three_seam)
    for t in (3,7):
        counts=Counter(); survivors=[]
        for i,j in combinations(range(1,t+1),2):
            for r in range(i,j):
                for first in (1,3):
                    c=tuple(int(k!=r) for k in range(t+1))
                    g=host(c,7,4,i,j,first,True)
                    hist=census(g)
                    dyadic=tuple(sorted(k for k in hist if k&(k-1)==0))
                    counts[dyadic]+=1
                    if not dyadic:
                        survivors.append((r,i,j,first))
        print('t',t,'dyadic supports',counts,'first avoiding',survivors[:12])


if __name__=='__main__':
    main()
