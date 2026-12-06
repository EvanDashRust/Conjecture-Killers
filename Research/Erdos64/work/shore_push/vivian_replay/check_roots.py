"""Independent root restoration and short-cycle search on the literal edge rows."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

def read(path):
    for row in Path(path).open():
        f=list(map(int,row.split()))
        d,n,m=f[:3]
        assert len(f)==3+d+2*m
        tips=f[3:3+d]
        adj=[set() for _ in range(n)]
        for u,v in zip(f[3+d::2],f[4+d::2]):
            assert u!=v and v not in adj[u]
            adj[u].add(v);adj[v].add(u)
        yield n,d,tips,adj

def path(adj,s,t,goal):
    def walk(u,seen,k):
        if u==t:return k==0
        return k>0 and any(walk(v,seen|{v},k-1) for v in adj[u]-seen)
    return walk(s,{s},goal)

def check(file,mode,apex=False):
    counts=Counter();turns=Counter();orders=Counter();max_bad=Counter();sharp=None;lost_mark=0
    for n,d,tips,adj in read(file):
        counts[d]+=1
        deg=[len(nb)+tips.count(i) for i,nb in enumerate(adj)]
        assert all(2<=x<=8 for x in deg) and deg.count(2)==(mode=='defect')
        assert all(d1<=3 or deg[v]<=3 for u,(d1,nb) in enumerate(zip(deg,adj)) for v in nb)
        if mode=='defect':
            if d<=2:assert (d,n,tips)==(2,1,[0,0])
            if d==3:assert n==2 and len(set(tips))<3
            continue
        if d<3 or len(set(tips))!=d:continue
        if not apex and any(v in adj[u] for i,u in enumerate(tips) for v in tips[i+1:]):continue
        eligible=set()
        for i,u in enumerate(tips):
            for j in range(i+1,d):
                if any(path(adj,u,tips[j],k) for k in (2,6,14)):eligible.add((i,j))
        if not all(any(mark not in pair for pair in eligible) for mark in range(d)):lost_mark+=1
        turns[d,len(eligible),d*(d-1)//2]+=1
        orders[d,n+1]+=1
        alpha=max(len(S) for k in range(1,d+1) for S in combinations(range(d),k)
                  if not (eligible & set(combinations(S,2))))
        max_bad[d,alpha]+=1
        if sharp is None or alpha>sharp[0]:sharp=(alpha,n,d,tips,sorted((u,v) for u in range(n) for v in adj[u] if u<v),next(S for S in combinations(range(d),alpha) if not (eligible & set(combinations(S,2)))))
    print('boundary multiplicities',sorted(counts.items()))
    if mode=='ordinary':
        print('rootable (degree,order)',sorted(orders.items()))
        print('physical turn menu (degree,attained,possible)',sorted(turns.items()))
        print('largest subset without an attainable turn (by degree)',sorted(max_bad.items()))
        print('sharp case',sharp)
        print('restorations with at least one inadmissible marked edge',lost_mark)
        if not apex:assert not lost_mark
    else:print('only two-socket terminal body is one site with coincident sockets; the three-socket body also has repeated hosts')
if __name__=='__main__':check(sys.argv[1],sys.argv[2],'--apex' in sys.argv)

