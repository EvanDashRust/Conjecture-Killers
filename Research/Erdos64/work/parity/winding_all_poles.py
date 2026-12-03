from winding_odd import *
from collections import defaultdict
def dyad_in(T,m):
    if not m:return False
    z=1
    for _ in range(m):
        v=z;z=0
        for a in T:z|=v<<a
    return any((z>>p)&1 for p in POW if p<m*max(T)+1)
@lru_cache(None)
def models(K,a,b):
    ms=[]
    for name,Z,m,n in lattice_models(K):
        if (1,0)in Z or (0,1)in Z or dyad_in(a,m)or dyad_in(b,n):continue
        ok={(k,j)for k,j in product(range(1,K+1),repeat=2)if valid(k,j,lambda u,v:(u,v)in Z)}
        ms.append((name,ok))
    return ms
def types():
    A=set()
    for typ in ['A7','H15']:
        g=graph6(LIB[typ])
        E=[(u,v)for u,row in enumerate(g)for v in bits(row)if u<v]if typ=='A7'else [(5,6)]
        for e in E:
            w=tuple(sorted({c for c,h in rooted(typ,e,e[0]) if h==0}))
            for s in range(3): A.add((w,tuple(sorted(rooted(typ,e,s)))))
    return sorted(A)
if __name__=='__main__':
 import sys
 K=int(sys.argv[1]);M=int(sys.argv[2]);A=types()
 for r in range(M):
    bad=[]
    for s in range(r+1):
        for (u,a),(v,b) in combinations_with_replacement(A,2):
            rr=set(opts(a,b,K,r,s))
            for name,O in models(K,u,v):
                if not rr&O:
                    bad.append((u,v,s,name));break
    print('d',r+1,'bad',len(bad),'first',bad[:3],flush=True)
