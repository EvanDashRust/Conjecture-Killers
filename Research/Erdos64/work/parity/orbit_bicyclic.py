"""Test bicyclic locally maximal orbit layers, allowing unbounded side trees.

For a core graph of degree two or three, each degree-two vertex can support
one safe branch A_n from the tree theorem. If every possible pair of branches
has no dyadic leaf distance along every simple core path then the outer layer
passes this necessary test. A survivor is not yet a dyadic-free physical graph.
"""
from functools import lru_cache
from itertools import combinations,combinations_with_replacement
from pathlib import Path
from collections import Counter
import argparse,json,time


@lru_cache(None)
def profile(n):
    if n<2:return frozenset([n+1])
    k=n//2
    if n%2:return frozenset(range(5,4*k+2,4))|{2*s-2 for s in profile(k+1)}
    return frozenset(range(3,4*k,4))|{2*s for s in profile(k)}


@lru_cache(None)
def idx(cap):
    reps={frozenset(x for x in profile(i) if x<=cap):i for i in reversed(range(4*cap))}
    keep=sorted((p for p in reps if not any(q<p for q in reps)),key=lambda s:(len(s),sorted(s)))
    return tuple(reps[p] for p in keep)


def form(s,a,b,c):
    g=[set(),set()]
    def route(u,v,l):
        path=[u]
        for _ in range(l-1):path.append(len(g));g.append(set())
        path.append(v)
        for x,y in zip(path,path[1:]):
            assert x!=y and y not in g[x];g[x].add(y);g[y].add(x)
    if s=='theta':
        for L in (a,b,c):route(0,1,L)
    else:
        route(0,0,a);route(1,1,b);route(0,1,c)
    return g


@lru_cache(None)
def allowed(cap,ds):
    I=idx(cap);m=len(I);p=[tuple(x for x in profile(i) if x<=cap) for i in I]
    bad={v-2*d for d in ds for v in (1<<j for j in range(1,cap.bit_length())) if v-2*d>=2}
    return [sum(1<<j for j in range(m) if all(a+b not in bad for a in p[i] for b in p[j])) for i in range(m)]


def test(s,a,b,c,cap,steps):
    cyc=([a+b,b+c,c+a] if s=='theta' else [a,b])
    if any(not (L&(L-1)) for L in cyc):return 'core-dyadic',None,0
    g=form(s,a,b,c);U=[i for i,r in enumerate(g) if len(r)==2];D={}
    for i in U:
        paths={j:set() for j in U if j!=i}
        def dfs(v,used,d):
            if v in paths:paths[v].add(d)
            if 2*d+2>=cap:return
            for w in g[v]:
                if w not in used:dfs(w,used|{w},d+1)
        dfs(i,{i},0)
        for j,P in paths.items():D[i,j]=allowed(cap,tuple(sorted(P)))
    I=idx(cap);nodes=0
    def color(w,domains):
        nonlocal nodes
        nodes+=1
        if nodes>steps:raise TimeoutError
        if not domains:return w.copy()
        i=min(domains,key=lambda j:domains[j].bit_count());z=domains[i]
        while z:
            bit=z&-z;z-=bit;t=bit.bit_length()-1
            nxt={j:mask&D[i,j][t] for j,mask in domains.items() if j!=i}
            if any(v==0 for v in nxt.values()):continue
            w[i]=I[t];ans=color(w,nxt)
            if ans is not None:return ans
        return None
    try:ans=color({},{j:(1<<len(I))-1 for j in U})
    except TimeoutError:return 'unknown',None,nodes
    return ('survivor' if ans is not None else 'excluded'),ans,nodes


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shape',choices=['theta','dumbbell']);ap.add_argument('out',type=Path)
    ap.add_argument('--max',type=int,default=10);ap.add_argument('--cap',type=int,default=32);ap.add_argument('--steps',type=int,default=50000)
    a=ap.parse_args();res=[];hist=Counter()
    trip=([t for t in combinations_with_replacement(range(1,a.max+1),3) if t[1]>1] if a.shape=='theta' else
          [(u,v,l) for u,v in combinations_with_replacement(range(3,a.max+1),2) for l in range(1,a.max+1)])
    for t in trip:
        st,model,nodes=test(a.shape,*t,a.cap,a.steps);res.append([t,st,model,nodes]);hist[st]+=1
    a.out.write_text(json.dumps(dict(shape=a.shape,cap=a.cap,steps=a.steps,maximum=a.max,rows=res)))
    print(a.shape,a.cap,a.max,dict(hist),flush=True)
