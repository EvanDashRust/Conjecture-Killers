"""Finite tests of the route, parity and expansion steps, not of embedded loss."""
from random import Random
from itertools import combinations
from collections import Counter

rng=Random(64109)
stats=Counter()

def edge(x,y):return tuple(sorted((x,y)))
def routeedges(r):return {edge(x,y) for x,y in zip(r,r[1:])}
def paths(adj,s,t,allowed=None):
    def visit(r):
        if r[-1]==t:
            yield r
        else:
            for u in adj[r[-1]]:
                if u not in r and (allowed is None or u in allowed or u==t):
                    yield from visit(r+(u,))
    yield from visit((s,))

for case in range(100):
    n=rng.randrange(4,8)
    edges={edge(i,(i+1)%n) for i in range(n)}
    for e in combinations(range(n),2):
        if rng.random()<.25:edges.add(e)
    ws={e:rng.randint(1,9) for e in edges}
    adj=[set()for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    K=max(sum(ws[e]for e in routeedges(r))+ws[edge(u,v)]
          for u,v in edges for r in paths(adj,u,v) if len(r)>2)
    pp=list(paths(adj,0,n//2))
    costs={r:sum(ws[e]for e in routeedges(r)) for r in pp}
    for r in pp:
        sites=set(r)
        extra=set(range(n))-sites
        shortcuts=[]
        for i,j in combinations(range(len(r)),2):
            for q in paths(adj,r[i],r[j],extra):
                if len(q)==2 and j==i+1:continue
                span=sum(ws[e] for e in routeedges(r[i:j+1]))
                sub=sum(ws[e] for e in routeedges(q))
                assert span+sub<=K
                if span>sub:shortcuts.append((i,j))
        for w in extra:
            cc={w}
            while True:
                nxt=cc|{k for x in cc for k in adj[x]&extra}
                if nxt==cc:break
                cc=nxt
            contacts={i for v in cc for i in adj[v]&sites}
            ce={e for e in edges if set(e)&cc}
            assert len(contacts)>=2
            for x in contacts:
                found=set()
                for y in contacts-{x}:
                    for q in paths(adj,x,y,cc):
                        if len(q)>2:found|=routeedges(q)
                assert ce<=found
                stats["component to tip coverage"]+=len(ce)
        for k in range(min(len(r)-1,2)+1):
            for mark in combinations(range(len(r)-1),k):
                terminal=not any(all(t<i or t>=j for t in mark) for i,j in shortcuts)
                if terminal:assert costs[r]<=8*K*(k+1)+k*K
                stats["marked routes"]+=1

for trial in range(1000):
    K=rng.randint(2,30)
    increments=[rng.choice([1,2]) for _ in range(4*K+4)]
    totals={0}
    for i in increments:totals|={x+i for x in totals}
    assert set(range(0,4*K+5,2))<=totals
    menu={0}
    for _ in range(rng.randint(1,6)):
        step={0,1}
        for _ in range(rng.randint(1,8)):
            step.add(max(step)+rng.randint(1,max(1,K-1)))
            if rng.random()>.4:step.add(max(step)+1)
        step|={v+1 for v in step if v!=max(step)}
        step.add(max(step)+1)
        menu={x+y for x in menu for y in step}
    assert all(any(x%2!=y%2 and abs(x-y)<=K+1 for y in menu)
               for x in menu)
    rich={x+y for x in menu for y in range(0,4*K+5,2)}
    assert set(range(min(menu)+2*K+2,max(menu)+1))<=rich
    stats["even reserve packets"]+=1

for _ in range(3000):
    K=rng.randint(4,200)
    J=rng.randint(10,100)*K
    nu=rng.randint(1,16*K)
    nk=rng.randint(0,20*K)
    units=100*K*J+rng.randint(0,K*K)
    assert (units-2*nk-K)//J-nu-nk >= K
    stats["window budgets"]+=1
for k,n in sorted(stats.items()):print(k,n)
