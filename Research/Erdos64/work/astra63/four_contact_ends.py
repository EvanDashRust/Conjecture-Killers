"""Connected width-four ends in a cyclically four-edge-connected cubic host of girth >=5."""
from itertools import permutations,combinations
from collections import Counter
from functools import cache
import json

SHORT={3,4,8,16}
def rows(n,E):
    adj=[0]*n
    for a,b in E:
        assert a!=b and not(adj[a]>>b&1)
        adj[a]|=1<<b;adj[b]|=1<<a
    return adj
def bits(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m-=b
def has_cycle(A):
    n=len(A)
    def walk(s,v,mask,l):
        if l in SHORT and A[v]>>s&1:return True
        if l==16:return False
        return any(walk(s,w,mask|(1<<w),l+1) for w in bits(A[v]&~mask&~((1<<(s+1))-1)))
    return any(walk(v,v,1<<v,1) for v in range(n))
def separated(A):
    n=len(A)
    # All four boundary vertices are wired to a common outside for this test.
    allv=(1<<n)-1
    for T in combinations(range(n),3):
        cut=sum(1<<i for i in T)
        got=15&~cut
        fringe=got
        while fringe:
            new=0
            for v in bits(fringe):new|=A[v]
            fringe=new & ~(got|cut)
            got|=fringe
        if (allv & ~(got|cut)).bit_count()>=2:return True
    return False
def canonical(A,bcount):
    # Equitable refinement, then complete individualization; initial colors mark boundary vs interior.
    n=len(A)
    def refine(part):
        while True:
            new=[]
            masks=[sum(1<<v for v in g) for g in part]
            for g in part:
                groups={}
                for u in g:
                    sig=tuple((A[u]&m).bit_count() for m in masks)
                    groups.setdefault(sig,[]).append(u)
                new.extend(groups[k] for k in sorted(groups))
            if len(new)==len(part):return new
            part=new
    def recur(part):
        part=refine(part)
        j=next((i for i,c in enumerate(part) if len(c)>1),None)
        if j is None:
            order=[c[0] for c in part]
            return tuple(sum(1<<i for i,v in enumerate(order) if A[u]>>v&1) for u in order)
        cell=part[j]
        return min(recur(part[:j]+[[u],[v for v in cell if v!=u]]+part[j+1:]) for u in cell)
    return recur([list(range(bcount)),list(range(bcount,n))])
def edges(A):
    return [(i,j) for i,a in enumerate(A) for j in bits(a) if i<j]
def options(pool):
    out=[]
    for b,canon in pool:
        old=edges(canon)
        seen=set()
        for p in permutations(range(5),b):
            if 4 not in p: continue
            ids=list(p)+list(range(5,5+len(canon)-b))
            E=tuple(sorted(tuple(sorted((ids[a],ids[d]))) for a,d in old))
            if E in seen:continue
            seen.add(E)
            degree=tuple(sum(i in e for e in E) for i in range(5))
            out.append((degree,len(canon)-b,E))
    return out
def search(rounds=12,limit=100000):
    pool={(3,canonical(rows(4,[(0,3),(1,3),(2,3)]),3))}
    for rnd in range(rounds):
        opts=options(pool)
        nxt=set(pool)
        count=Counter()
        for mask in range(16):
            deg=[int(bool(mask>>v&1)) for v in range(4)]
            free=3-sum(deg)
            if free<0:continue
            start=[(v,4) for v in range(4) if deg[v]]
            def dfs(j,n,E,used,need):
                if need==0:
                    if min(used[:4])==0:return
                    A=rows(n,E)
                    if separated(A):return
                    nxt.add((4,canonical(A,4)))
                    count["eligible labelled completions"]+=1
                    return
                for k in range(j,len(opts)):
                    dd,size,ee=opts[k]
                    if dd[4]>need or any(x+y>2 for x,y in zip(used,dd[:4])):continue
                    ins=[(a if a<5 else a+n-5,b if b<5 else b+n-5) for a,b in ee]
                    total=E+ins
                    count["assembled"]+=1
                    if count["assembled"]>limit:raise RuntimeError(("placement limit",rnd+1,len(nxt)))
                    if has_cycle(rows(n+size,total)):continue
                    dfs(k,n+size,total,tuple(x+y for x,y in zip(used,dd[:4])),need-dd[4])
            dfs(0,5,start,tuple(deg),free)
        print("round",rnd+1,"shapes",len(nxt),"max interior",max(len(A)-b for b,A in nxt),dict(count),flush=True)
        if nxt==pool:
            break
        pool=nxt
    return pool
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--rounds",type=int,default=10);p.add_argument("--limit",type=int,default=100000);args=p.parse_args()
    search(args.rounds,args.limit)
