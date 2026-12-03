"""Triplicate a subset of vertices, identifying all three sheets outside it."""
from collections import Counter,deque
from itertools import combinations,product
from pathlib import Path
import json,sys,subprocess
from fused import code_graph
from fold import find_cycles
HERE=Path(__file__).parent


def gen(n):
    cmd=f'cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-geng -qcd3D3 {n}'
    r=subprocess.run(['wsl','-d','TheoremFactory-Checker','--','sh','-c',cmd],capture_output=True,text=True,check=True)
    return r.stdout.splitlines()


def forced(g,k):
    mask=0;counts={}
    for power in (4,8,16,32,64):
        if power>k:break
        count=0
        for w in find_cycles(g,power,10**18):
            for v in w:mask|=1<<v
            count+=1
            if mask==(1<<len(g))-1:return mask,counts
        counts[power]=count
    return mask,counts


def boundary_witness(g,s,k):
    for a,r in enumerate(g):
        if s>>a&1:continue
        def dfs(v,d,used):
            for w in g[v]:
                if w in used:continue
                l=d+1
                if not (s>>w&1):
                    if l>=2 and l&(l-1)==0 and 2*l<=k:
                        return a,w
                elif 2*l<k:
                    hit=dfs(w,l,used|{w})
                    if hit:return hit
        for w in r:
            if s>>w&1:
                hit=dfs(w,1,{a,w})
                if hit:return hit


def subsets(g,start,k,limit):
    if start.bit_count()>limit:return
    outside=[v for v in range(len(g))if not(start>>v&1)]
    for add in range(limit-start.bit_count()+1):
        for ns in combinations(outside,add):
            s=start|sum(1<<v for v in ns)
            if boundary_witness(g,s,k)is None:yield s


def internal_tree(g,s):
    edges=[(v,w)for v in range(len(g))for w in sorted(g[v])if v<w and s>>v&1 and s>>w&1]
    roots=list(range(len(g)));tree=[];chords=[]
    def root(v):
        while roots[v]!=v:v=roots[v]
        return v
    for v,w in edges:
        i,j=root(v),root(w)
        if i==j:chords.append((v,w))
        else:roots[i]=j;tree.append((v,w))
    return tree,chords


def covered(g,s,shifts,q=3):
    slots=[];n=0
    for v in range(len(g)):
        size=q if s>>v&1 else 1;slots.append(list(range(n,n+size)));n+=size
    h=[set()for _ in range(n)]
    for v in range(len(g)):
        for w in sorted(g[v]):
            if w<=v:continue
            dv,dw=len(slots[v]),len(slots[w]);z=shifts.get((v,w),0)
            for k in range(max(dv,dw)):
                a,b=slots[v][k%dv],slots[w][(k+z)%dw]
                h[a].add(b);h[b].add(a)
    assert min(map(len,h))>=3
    return h


def first(g,stop=None):
    k=4
    while k<=len(g)and(stop is None or k<=stop):
        if next(find_cycles(g,k,1),None)is not None:return k
        k*=2
    return None


def census(n,upper=None):
    counts=Counter();wins=[];codes=gen(n)
    if upper is not None:codes=codes[:upper]
    for i,code in enumerate(codes):
        g=code_graph(code);k=first(g)
        assert k is not None
        counts[f'base_{k}']+=1
        s0,_=forced(g,k);cap=(n-1)//2
        if s0.bit_count()>cap:continue
        counts['small initial support']+=1
        some=False;won=False
        for s in subsets(g,s0,k,cap):
            if not some:counts['feasible support']+=1;some=True
            counts['split sets']+=1
            tree,chords=internal_tree(g,s)
            for word in product(range(3),repeat=len(chords)):
                if word>=tuple((-x)%3 for x in word):continue
                counts['voltage assignments']+=1
                h=covered(g,s,dict(zip(chords,word)))
                if first(h,k)is not None:continue
                value=first(h)
                assert value is None or value*n>k*len(h)
                counts['strictly improving assignments']+=1
                if not won:
                    wins.append(dict(code=code,original=k,split=s,chords=chords,word=word,
                                     lifted_order=len(h),first_new=value,host=[sorted(r)for r in h]))
                    won=True
    ans=dict(n=n,hosts=len(codes),counts=counts,improving=sorted(wins,key=lambda w:(w['lifted_order'],-(w['first_new']or 1000))))
    (HERE/f'selective_three_{n}.json').write_text(json.dumps(ans))
    print(n,len(codes),counts,'improving hosts',len(wins),'best',[(w['lifted_order'],w['first_new'])for w in ans['improving'][:3]],flush=True)


if __name__=='__main__':
    for n in map(int,sys.argv[1:]):census(n)
