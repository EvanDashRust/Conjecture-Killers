"""Independent construction of all concrete small tree decomposition pieces.

Representations retain actual graph plus bag, and canonicalize using a
boundary-colored equitable partition followed by exact permutations.
"""
from width3_types import canonical
from fold import find_cycles
from itertools import combinations,permutations
from time import perf_counter
from collections import Counter
import sys

def make_graph(rows):
    return [set(j for j in range(len(rows))if m>>j&1)for m in rows]
def reorder(graph,front):
    order=tuple(front)+tuple(i for i in range(len(graph))if i not in front)
    remap={v:i for i,v in enumerate(order)}
    return [set(remap[v]for v in graph[u])for u in order]
def orientations(g,n):
    outs={}
    for p in permutations(range(n)):
        h=reorder(g,p)
        key=tuple(tuple(sorted(row)) for row in h)
        outs[key]=h
    return list(outs.values())
def join(g,h,n,cubic):
    if any(any(v<n and v in h[u]for v in g[u]) for u in range(n)):return
    if cubic and any(len(g[u])+len(h[u])>3 for u in range(n)):return
    new=[set(row) for row in g]+[set()for _ in h[n:]]
    ids=list(range(n))+list(range(len(g),len(new)))
    for u,row in enumerate(h):
        for v in row:new[ids[u]].add(ids[v])
    return new
def violates(g,target):
    for d in (4,8,16,32):
        if d>target or d>len(g):break
        if next(find_cycles(g,d,1),None):return True
    return False

def go(n,target,cubic,limit,max_n,timeout):
    base=[set([1]),set([0])]+[set() for _ in range(n-2)]
    nodes=[];seen=set();orient=[];over=0
    rejected=set()
    def store(g):
        nonlocal over
        if len(g)>max_n:over+=1;return
        key=canonical(g,range(n))
        if key in seen:return
        seen.add(key);new=reorder(make_graph(key[1]),key[0]);nodes.append(new);orient.append(orientations(new,n))
    store(base);i=0;start=perf_counter();total=0
    while i<len(nodes):
        g=nodes[i]
        if all(not g[a] or len(g[a])>=3 for a in range(n)):
            print('WIN',len(g),tuple(tuple(sorted(r))for r in g),flush=True);return
        for a in range(n):
            if len(g[a])>=3:
                new=[set(r)for r in g]+[set()]
                f=list(range(n));f[a]=len(g);store(reorder(new,f))
        for j in range(i+1):
            for h in orient[j]:
                u=join(g,h,n,cubic)
                if u is None:continue
                total+=1
                if not violates(u,target):store(u)
        i+=1
        if i%10==0 or i==len(nodes):print('i',i,'stored',len(nodes),'tests',total,'oversize',over,'maxgraph',max(map(len,nodes)),'seconds',round(perf_counter()-start,2),flush=True)
        if len(nodes)>limit or perf_counter()-start>timeout:print('budget',flush=True);return
    print('EXHAUSTED',over,flush=True)

if __name__=='__main__':
    go(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic',int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
