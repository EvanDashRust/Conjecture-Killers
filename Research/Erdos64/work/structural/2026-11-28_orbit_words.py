"""The period of every recurrent word whose weighted side branches avoid short dyadic paths."""
from collections import deque,Counter
from pathlib import Path
from math import gcd
from sys import argv

scope={};exec(Path(__file__).with_name('2026-11-28_orbit_ring.py').read_text(encoding='utf-8').split('if __name__')[0],scope)


def automaton(cap,limit=10**6):
    profiles=scope['profiles'](4*cap-1)
    allp=sorted(set(frozenset(s for s in p if s<=cap) for p in profiles),key=lambda p:(len(p),sorted(p)))
    reps=[]
    for p in allp:
        if not any(q<=p for q in reps):reps.append(p)
    n=len(reps);w=cap//2-1;full=(1<<n)-1
    proh={1<<i for i in range(1,cap.bit_length())}
    def allowed(p,q,d):return all(a+b+2*d not in proh for a in p for b in q)
    tab=[tuple(sum(1<<j for j,q in enumerate(reps) if allowed(p,q,d)) for d in range(1,w+1)) for p in reps]
    start=(full,)*w;states=[start];index={start:0};adj=[]
    for st in states:
        ds=st[0];nxt=st[1:]+(full,);row=[]
        while ds:
            b=ds&-ds;ds-=b;witness=b.bit_length()-1
            z=tuple(x&y for x,y in zip(nxt,tab[witness]))
            if not all(z):continue
            if z not in index:
                index[z]=len(states);states.append(z)
                if len(states)>limit:return len(states),None
            row.append(index[z])
        adj.append(row)
    # Tarjan's SCCs, with period from the gcd of depth differences on edges.
    import sys
    sys.setrecursionlimit(10**6)
    nex=0;st=[];inside=set();disc={};low={};hist=Counter()
    def dfs(v):
        nonlocal nex
        disc[v]=low[v]=nex;nex+=1;st.append(v);inside.add(v)
        for u in adj[v]:
            if u not in disc:dfs(u);low[v]=min(low[v],low[u])
            elif u in inside:low[v]=min(low[v],disc[u])
        if disc[v]==low[v]:
            comp=set()
            while True:
                u=st.pop();inside.remove(u);comp.add(u)
                if u==v:break
            if len(comp)==1 and v not in adj[v]:return
            depth={v:0};q=deque([v]);period=0
            while q:
                a=q.popleft()
                for b in adj[a]:
                    if b not in comp:continue
                    if b not in depth:depth[b]=depth[a]+1;q.append(b)
                    period=gcd(period,depth[a]+1-depth[b])
            hist[(len(comp),period)]+=1
    dfs(0)
    return len(states),dict(hist)


if __name__=='__main__':
    for c in argv[1:]:print(c,automaton(int(c)),flush=True)
