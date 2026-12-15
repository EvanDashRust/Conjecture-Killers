"""Test the exchange of physical spine segments against one clean exterior ear."""
from itertools import combinations,permutations,product
from collections import Counter
from atom_width import width3

def width_ok(n,E):
    g=[0]*n
    for a,b in E:
        g[a]|=1<<b;g[b]|=1<<a
    ans=width3(tuple(g))
    width3.cache_clear()
    return ans
def canon_edges(E):
    return tuple(sorted(tuple(sorted(e)) for e in E))
def neighbor(n,E):
    A=[set() for _ in range(n)]
    for x,y in E:A[x].add(y);A[y].add(x)
    return A
def iso(n,E,F):
    A=neighbor(n,E);B=neighbor(n,F)
    m={}
    def go():
        if len(m)==n:return True
        u=max((v for v in range(n) if v not in m),key=lambda x:sum(w in m for w in A[x]))
        for v in range(n):
            if v in m.values() or len(A[u])!=len(B[v]):continue
            if all((p in A[u])==(q in B[v]) for p,q in m.items()):
                m[u]=v
                if go():return True
                del m[u]
        return False
    return go()
def split_models(n,E,mixed=False):
    A=neighbor(n,E)
    p=[]
    for u in range(n):
        ns=sorted(A[u])
        p.append([frozenset((ns[0],w)) for w in ns[1:]])
    # Original base automorphisms act on incident partitions.
    autos=[f for f in permutations(range(n)) if all(f[b] in A[f[a]] for a,b in E)]
    seen=set()
    for choice in product(range(4 if mixed else 3),repeat=n):
        if choice in seen:continue
        rep=[p[i][j] if j<3 else None for i,j in enumerate(choice)]
        for f in autos:
            re=[-1]*n
            for i in range(n):
                v=f[i]
                if rep[i] is None:
                    re[v]=3
                    continue
                z=frozenset(f[x] for x in rep[i])
                re[v]=p[v].index(z if z in p[v] else frozenset(A[v]-z))
            seen.add(tuple(re))
        nxt=n
        extra={}
        for u in range(n):
            if rep[u] is not None:
                extra[u]=nxt
                nxt+=1
        def port(u,v):
            return u if rep[u] is None or v in rep[u] else extra[u]
        out=list(extra.items())+[(port(u,v),port(v,u)) for u,v in E]
        yield nxt,canon_edges(out)
def models(mixed=False):
    v8=canon_edges([(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)])
    prism=canon_edges([(5*j+i,5*j+(i+1)%5) for i in range(5) for j in range(2)]+[(i,5+i) for i in range(5)])
    out=[(8,v8),(10,prism)]
    for n,base in [(5,list(combinations(range(5),2))),(6,[(a,b) for a,b in combinations(range(6),2) if a//2!=b//2])]:
        for order,E in split_models(n,base,mixed):
            if not all(width_ok(order,E[:i]+E[i+1:]) for i in range(len(E))):continue
            if all(m!=order or not iso(m,E,F) for m,F in out):out.append((order,E))
    return out
def exchanges(n,E):
    counts=Counter()
    fail=[]
    for i,j in combinations(range(len(E)),2):
        a,b=E[i];c,d=E[j]
        if len({a,b,c,d})<4:continue
        base=[e for k,e in enumerate(E) if k not in (i,j)]
        legs=[(a,n),(b,n),(c,n+1),(d,n+1)]
        new=base+legs+[(n,n+1)]
        can=[l for l in legs if not width_ok(n+2,[e for e in new if e!=l])]
        other=[l for l in base if not width_ok(n+2,[e for e in new if e!=l])]
        counts[len(can),bool(other)]+=1
        if not can:fail.append((E[i],E[j],other))
    return counts,fail
if __name__=="__main__":
    for i,(n,E) in enumerate(models()):
        counts,fail=exchanges(n,E)
        print("model",i,"branch vertices",n,dict(counts),"first missing endpoint exchange",fail[:1],flush=True)
