"""Boolean interpolation order of disjoint two-edge routes in one polygon."""
from functools import lru_cache
from itertools import combinations
from collections import defaultdict
from pathlib import Path
import json,sys
def patterns(n):
    mids=[((1<<((i-1)%n))|(1<<i)|(1<<((i+1)%n)),(1<<((i-1)%n))|(1<<((i+1)%n)))for i in range(n)]
    out={0:()}
    def dfs(start,used,ends,m):
        for i in range(start,n):
            full,ee=mids[i]
            if full&used:continue
            es=ends|ee;ns=m+(i,);out.setdefault(es,ns)
            dfs(i+1,used|full,es,ns)
    dfs(0,0,0,())
    return out
def interp(n):
    pats=patterns(n);E=sorted(pats);by=[defaultdict(int) for _ in range(2*(n//3)+1)]
    for i,e in enumerate(E):
        s=e
        while True:
            by[s.bit_count()][s]|=1<<i
            if not s:break
            s=(s-1)&e
    basis={}
    for k,raw in enumerate(by):
        for s,a in raw.items():
            while a:
                j=a.bit_length()-1
                if j not in basis:basis[j]=a;break
                a^=basis[j]
        if 0 in basis:return n,len(E),k
if __name__=='__main__':
    for n in range(3,int(sys.argv[1])+1):
        print(*interp(n),flush=True)
