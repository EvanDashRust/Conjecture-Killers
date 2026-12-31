"""All equality types of a chosen shortest arm tree on a path of T sites.
Each type is first built as a plain graph. DFS scans simple paths from
marks and simple cycles through the newest position. No external library.
"""
from pathlib import Path
from collections import Counter
from functools import cache

def all_next(W):
    n=len(W)
    for i in [0,1,2,3]:
        # Reuse an old suffix of length i, or take a fresh mark for i=0.
        suffixes={v[3-i:] for v in W} if i else {()}
        for t in sorted(suffixes):
            yield W+((n,)*(3-i)+t,)

def graph(W,ring=False):
    n=len(W)
    g=[0]*(4*n)
    def edge(u,v):
        g[u]|=1<<v;g[v]|=1<<u
    marked=set()
    for i,w in enumerate(W):
        x=4*i
        if i:edge(x,x-4)
        for j,p in enumerate(w,1):
            y=4*p+j;edge(x,y);x=y
        marked.add(x)
    if ring:edge(0,4*(n-1))
    return g,marked

def admissible(W,ring=False):
    n=len(W)
    if n>8 and W[n-9][2]!=W[-1][2]:
        # The separation-eight path to unequal labels has length fourteen.
        return False
    g,m=graph(W,ring)
    root=4*(n-1)
    # In an extension any newly created cycle goes through the newest site.
    stack=[(root,1<<root,0)]
    while stack:
        v,seen,d=stack.pop()
        T=g[v]
        if d in (3,7,15) and (T>>root)&1:return False
        if d<15:
            T&=~seen
            while T:
                b=T&-T;T^=b;stack.append((b.bit_length()-1,seen|b,d+1))
    for s in m:
        stack=[(s,1<<s,0)]
        while stack:
            v,seen,d=stack.pop()
            if d in (2,6,14) and v in m:return False
            if d<14:
                T=g[v]&~seen
                while T:
                    b=T&-T;T^=b;stack.append((b.bit_length()-1,seen|b,d+1))
    return True

def main():
    rows=[()]
    for k in range(1,12):
        rows=[w for v in rows for w in all_next(v) if admissible(w)]
        c=sum(admissible(w,True)for w in rows) if k>=3 else 0
        print(k,len(rows),c,flush=True)
        if k==10:
            for w in rows:print('survivor',' '.join(''.join(map(str,z))for z in w))
    assert not rows

if __name__=='__main__':
    main()
