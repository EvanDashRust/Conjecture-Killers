"""Cut long edges of a rank-two orbit core into two independent finite arms.

All constraints use a simple path in the displayed graph.  Long segments of
length at least 2R+1 have disjoint R-site prefixes.  A negative SAT result
therefore applies to all completions.  A positive result is only a local model.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
from collections import Counter
import argparse, json, sys, time

from orbit_bicyclic import profile
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'constructions'/'rotation_deps'))
from pysat.solvers import Solver
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType


@lru_cache(None)
def alphabet(cap):
    # At cap<=32 precision is certified by OrbitRingPhase.lean.
    types={}
    for n in range(4*cap):
        p=frozenset(x for x in profile(n) if x<=cap)
        good=(n==1 or n>0 and n%2==0)
        assert p not in types or types[p][1]==good
        types.setdefault(p,(n,good))
    ps=sorted((p for p,(_,g) in types.items() if not any(q<p and h==g for q,(_,h) in types.items())),key=lambda p:types[p])
    return [types[p][0] for p in ps],[types[p][1] for p in ps],ps


@lru_cache(None)
def compatibility(cap,distances):
    _,_,ps=alphabet(cap)
    bad={2**k-2*d for k in range(1,cap.bit_length()) for d in distances}
    return [[j for j,q in enumerate(ps) if all(x+y not in bad for x in p for y in q)] for p in ps]


def instance(shape,L,r,cap):
    edges={'theta':[(0,1)]*3,'dumbbell':[(0,0),(1,1),(0,1)],'eight':[(0,0),(0,0)]}[shape]
    n=max(max(e) for e in edges)+1
    g=[set() for _ in range(n)];expected=[];sites=[]
    def chain(u,v,steps,ray):
        p=[u]
        for i in range(1,steps+1):
            if i==steps and not ray:
                p.append(v)
            else:
                w=len(g);g.append(set());sites.append(w);p.append(w)
                if i%2==0 and (not ray or i<=4):expected.append(w)
        for a,b in zip(p,p[1:]):
            assert a!=b and a not in g[b]
            g[a].add(b);g[b].add(a)
    for (u,v),l in zip(edges,L):
        if l:chain(u,v,l,False)
        else:chain(u,None,r,True);chain(v,None,r,True)
    distances={}
    for s in sites:
        def visit(v,path,d):
            if v>s:distances.setdefault((s,v),set()).add(d)
            if 2*d+2>=cap:return
            for w in g[v]:
                if w not in path:visit(w,path|{w},d+1)
        visit(s,{s},0)
    return sites,expected,distances


def audit(shape,L,r,cap):
    cycles=([a+b for i,a in enumerate(L) for b in L[:i] if a and b] if shape=='theta' else [x for x in L[:2] if x])
    if any(k&(k-1)==0 for k in cycles):return 'core-power',None
    sites,expect,D=instance(shape,L,r,cap)
    labels,flags,_=alphabet(cap);m=len(labels);ids=IDPool()
    X={v:[ids.id((v,j)) for j in range(m)] for v in sites};cs=[]
    for v in sites:
        cs.append(X[v]);cs+=CardEnc.atmost(X[v],1,vpool=ids,encoding=EncType.seqcounter).clauses
    for (u,v),ds in D.items():
        if v not in X:continue
        for j,good in enumerate(compatibility(cap,tuple(sorted(ds)))):
            if len(good)<m:cs.append([-X[u][j],*[X[v][k] for k in good]])
    odd=any(l&1 for l in L)
    if not odd:cs.append([x for v in expect for x,b in zip(X[v],flags) if not b])
    with Solver(name='cadical195',bootstrap_with=cs) as solver:
        if not solver.solve():return ('excluded-odd' if odd else 'descent'),None
        model=set(solver.get_model())
        return 'countermodel',{v:labels[next(j for j,x in enumerate(X[v]) if x in model)] for v in sites}


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('shape',choices=['theta','dumbbell','eight']);ap.add_argument('file',type=Path)
    ap.add_argument('--radius',type=int,default=7);ap.add_argument('--cap',type=int,default=32);ap.add_argument('--max',type=int,default=14)
    ap.add_argument('--long',type=int,default=1);args=ap.parse_args();M=args.max
    if args.shape=='theta':
        trip=[t for t in combinations_with_replacement(range(M+1),3) if t.count(1)<=1]
    elif args.shape=='eight':trip=list(combinations_with_replacement([0,*range(3,M+1)],2))
    else:trip=[(*p,c) for p in combinations_with_replacement([0,*range(3,M+1)],2) for c in range(M+1)]
    rows=[];counts=Counter()
    for t in trip:
        if t.count(0)!=args.long:continue
        status,w=audit(args.shape,t,args.radius,args.cap);counts[status]+=1;rows.append([t,status,w])
    args.file.write_text(json.dumps(dict(shape=args.shape,cap=args.cap,radius=args.radius,maximum=M,rows=rows)))
    print(args.shape,args.long,dict(counts),flush=True)
