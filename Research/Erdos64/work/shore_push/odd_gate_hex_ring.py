"""One short odd polygon linking two ends of a chain of alternating-port hexagons."""
from collections import Counter
from itertools import product
import json


def menu(c,span,donor):
    # Each entry is a bitset of absolute physical lengths at the chosen tip.
    bank=[1<<span,0]
    for i,e in enumerate(c[:-1]):
        succ=[0,0]
        for old,new in product(range(2),repeat=2):
            m=bank[old]<<(1+2*new+(old^new^e))
            succ[new]|=m
            if new and i==donor:
                succ[new]|=m<<4
        bank=succ
    return (bank[0]<<c[-1])|(bank[1]<<(1^c[-1]))


def finite():
    rows=[]
    for t in range(2,11):
        bad=Counter()
        sample={}
        tested=0
        for c in product((0,1),repeat=t+1):
            for span in range(1,5):
                if (t+span+sum(c))%2:continue
                for site in range(t):
                    tested+=1
                    m=menu(c,span,site)
                    if not any(m>>p&1 for p in (4,8,16,32,64)):
                        bad[span]+=1
                        sample.setdefault(span,(c,site))
        rows.append(dict(t=t,tested=tested,missing=bad,first=sample))
    return rows


def physical(c,span,q,donor,spares=None):
    # seam i has tips 2i and 2i+1. Sector zero is the odd polygon.
    t=len(c)-1
    g=[set() for _ in range(2*(t+1))]
    def edge(u,v):
        assert u!=v and v not in g[u]
        g[u].add(v);g[v].add(u)
    def path(u,v,k):
        pts=[u]
        for _ in range(k-1):
            w=len(g);g.append(set());edge(pts[-1],w);pts.append(w)
        edge(pts[-1],v)
        return pts+[v]
    for i in range(t+1):
        edge(2*i,2*i+1)
    for i in range(t+1):
        costs=(span,q-2-span) if not i else (1,3)
        for s,k in enumerate(costs):
            pts=path(2*i+s,2*((i+1)%(t+1))+(s^c[i]),k)
            if i and s and spares is not None:
                spares.append((pts[1],pts[2]))
            if i and i-1==donor and s:
                path(pts[1],pts[2],5)
    return g


def census(g):
    counts=Counter()
    for s in range(len(g)):
        def visit(u,seen,n,first):
            if n>=3 and s in g[u] and first<u:
                counts[n]+=1
            for v in g[u]:
                if v>s and not (seen>>v)&1:
                    visit(v,seen|(1<<v),n+1,first)
        for v in g[s]:
            if v>s:visit(v,(1<<s)|(1<<v),2,v)
    return counts


def check_geometry():
    checked=0
    for t in (2,3,4):
        for c in product((0,1),repeat=t+1):
            for q in (5,7):
                for a in range(1,q-2):
                    if (t+a+sum(c))%2:continue
                    for h in range(t):
                        g=physical(c,a,q,h)
                        true=set(census(g))
                        bank=menu(c,a,h)
                        assert all(k in true for k in range(bank.bit_length()) if bank>>k&1)
                        checked+=1
    controls={}
    for t in (3,7,15):
        c=(1,)*(t+1)
        g=physical(c,3,7,None)
        found=census(g)
        assert not any(k&(k-1)==0 for k in found)
        controls[t]=dict(order=len(g),degree_two=sum(len(ns)==2 for ns in g),lengths=sorted(found))
    return dict(physical_menus=checked,bare_controls=controls)


if __name__=='__main__':
    print(json.dumps(dict(small=finite(),geometry=check_geometry()),separators=(',',':')))
