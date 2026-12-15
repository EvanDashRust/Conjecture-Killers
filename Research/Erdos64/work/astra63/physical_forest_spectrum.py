"""Exact simple path/cycle spectra by eliminating vertices and joining physical linear forests."""
import json
from itertools import combinations
from pathlib import Path
from argparse import ArgumentParser
from functools import cache

EMPTY=((),())
CYCLE=((-1,),())
@cache
def merge(A,B):
    if A==EMPTY:return B
    if B==EMPTY:return A
    if A==CYCLE or B==CYCLE:return
    interior=set(A[0]);ends={x for e in A[1] for x in e}
    i2=set(B[0]);e2={x for e in B[1] for x in e}
    if interior&(i2|e2) or i2&ends:return
    middle=interior|i2|(ends&e2)
    adj={}
    for x,y in A[1]+B[1]:
        adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
    pairs=[];closed=0
    while adj:
        start=next(iter(adj))
        comp={start}
        stack=[start]
        while stack:
            u=stack.pop()
            for w in adj[u]:
                if w not in comp:comp.add(w);stack.append(w)
        term=sorted(x for x in comp if len(adj[x])==1)
        if term:pairs.append(tuple(term))
        else:closed+=1
        for x in comp:del adj[x]
    if closed:
        return CYCLE if closed==1 and not pairs else None
    return tuple(sorted(middle)),tuple(sorted(pairs))
@cache
def sums(x,y):
    c=0
    while x:
        bit=x&-x;c|=y<<(bit.bit_length()-1);x-=bit
    return c
def join(L,R):
    out={}
    for a,x in L.items():
        for b,y in R.items():
            t=merge(a,b)
            if t is not None:out[t]=out.get(t,0)|sums(x,y)
    return out
def order(n,E):
    adj={v:set() for v in range(n)}
    for u,v in E:adj[u].add(v);adj[v].add(u)
    out=[]
    while adj:
        v=min(adj,key=lambda v:(len(adj[v]),sum(y not in adj[x] for x,y in combinations(adj[v],2))))
        out.append(v)
        nb=adj.pop(v)
        for u in nb:adj[u].discard(v);adj[u]|=nb-{u}
    return out
def solve(n,E,term):
    base=order(n,E)
    perm=[v for v in base if v not in term]+list(term)
    rank={v:i for i,v in enumerate(perm)}
    factors=[[] for _ in range(n+1)]
    def enqueue(sc,table,start=0):
        idx=min((rank[u] for u in sc if rank[u]>=start and u not in term),default=n)
        factors[idx].append((sc,table))
    for u,v in E:
        edge=tuple(sorted((u,v)))
        enqueue({u,v},{EMPTY:1,((),(edge,)):2})
    for k,v in enumerate(perm):
        if v in term:continue
        scope=set()
        result={EMPTY:1}
        for S,R in factors[k]:
            result=join(result,R);scope|=S
        tab={}
        for t,m in result.items():
            if t==CYCLE:r=CYCLE
            elif any(v in e for e in t[1]):continue
            else:r=tuple(x for x in t[0] if x!=v),t[1]
            tab[r]=tab.get(r,0)|m
        enqueue(scope-{v},tab,k+1)
    result={EMPTY:1}
    for _,R in factors[-1]:result=join(result,R)
    m=result.get(((),(tuple(sorted(term)),)) if term else CYCLE,0)
    return [i for i in range(m.bit_length()) if m>>i&1]
if __name__=="__main__":
    parser=ArgumentParser();parser.add_argument("graph",type=Path);args=parser.parse_args()
    data=json.loads(args.graph.read_text())
    E=data["edges"];n=data.get("vertices",data.get("n"))
    cycl=solve(n,E,())
    print("cycle spectrum",cycl)
    if "terminals" in data:print("terminal path spectrum",solve(n,E,tuple(data["terminals"])))
