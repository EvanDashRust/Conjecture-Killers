"""Standard-library finite proof of parity descent on EVERY bicyclic core.

Rerun with python verify_rank_two.py; no SAT dependency, no time cutoff.
The search propagates exact arc domains and branches over every remaining
value. A satisfiable contrary pattern raises with the actual assignment.
"""
from collections import Counter,deque
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import json,sys


def truncated(cap):
    # Enumerate all binary descendants (k,A_k,A_{k+1}), saturating k.
    def ev(k,a):
        return frozenset(x for x in [*(4*i-1 for i in range(1,k+1)),*(2*y for y in a)] if x<=cap)
    def od(k,b):
        # At cap 32, the child odd formula at cutoff 32 needs the parent
        # only through 17.  No omitted parent value can return below 32.
        return frozenset(x for x in [*(4*i+1 for i in range(1,k+1)),*(2*y-2 for y in b)] if x<=cap)
    states=[(1,frozenset({2}),frozenset({3,4}),True)];seen=set(states)
    types={frozenset({1}):False}
    for k,a,b,flag in states:
        assert a not in types or types[a]==flag
        types[a]=flag
        e=ev(k,a);o=od(k,b)
        for s in [(min(2*k,cap),e,o,True),(min(2*k+1,cap),o,ev(k+1,b),False)]:
            if s not in seen:seen.add(s);states.append(s)
    labels=sorted([p for p,v in types.items() if not any(q<p and v==w for q,w in types.items())],key=lambda p:(len(p),sorted(p)))
    return labels,[types[p] for p in labels],len(types),len(seen)


P,FLAGS,NT,NS=truncated(32)
assert len(P)==27 and NT==41 and NS==56
ELIG=sum(1<<j for j,g in enumerate(FLAGS) if g);ALL=(1<<len(P))-1


@lru_cache(None)
def compatible(ds):
    targets={v-2*d for d in ds for v in (2,4,8,16,32)}
    return tuple(sum(1<<j for j,q in enumerate(P) if all(a+b not in targets for a in p for b in q)) for p in P)


def prove(adj,tags,forced,one_bad):
    # tags are the labelled vertices. forced is an optional list of
    # (vertex,eligibility) pairs; one_bad is an optional disjunction.
    index={v:i for i,v in enumerate(tags)};n=len(tags);nb=[[] for _ in tags]
    for i,s in enumerate(tags):
        lens={};stack=[(s,frozenset([s]),0)]
        while stack:
            u,path,d=stack.pop()
            if u in index and index[u]>i:lens.setdefault(index[u],set()).add(d)
            if d<15:
                stack.extend((w,path|{w},d+1) for w in adj[u]-path)
        for j,ds in lens.items():
            a=compatible(tuple(sorted(ds)));nb[i].append((j,a));nb[j].append((i,a))
    starts=[ALL]*n
    for v,e in forced:starts[index[v]]&=(ELIG if e else ALL^ELIG)
    disj=None if one_bad is None else [index[v] for v in one_bad]
    nodes=0
    def dfs(D,Q):
        nonlocal nodes
        nodes+=1
        while True:
            while Q:
                u=Q.popleft()
                for v,mat in nb[u]:
                    w=D[v];mask=0
                    while w:
                        b=w&-w;w-=b
                        if mat[b.bit_length()-1]&D[u]:mask|=b
                    if not mask:return
                    if mask!=D[v]:D[v]=mask;Q.append(v)
            if disj is None:break
            pos=[v for v in disj if D[v]&~ELIG]
            if not pos:return
            if len(pos)!=1 or not D[pos[0]]&ELIG:break
            v=pos[0];D[v]&=~ELIG;Q.append(v)
        choices=[u for u,d in enumerate(D) if d&(d-1)]
        if not choices:raise ValueError(('contrary valid word',[(tags[i],sorted(P[d.bit_length()-1])) for i,d in enumerate(D)]))
        u=min(choices,key=lambda j:(D[j].bit_count(),-len(nb[j])))
        z=D[u]
        while z:
            bit=z&-z;z-=bit;E=D.copy();E[u]=bit;dfs(E,deque([u]))
    if disj is None:
        dfs(starts,deque(range(n)))
    else:
        # In infeasible cases a single pinned contrary tag propagates much
        # faster than a large unresolved disjunction on a nearly periodic arm.
        trials=disj;disj=None
        for v in trials:
            D=starts.copy();D[v]&=~ELIG
            if D[v]:dfs(D,deque([v,*range(n)]))
    return nodes


def core(shape,lengths,R):
    ends={'T':[(0,1)]*3,'B':[(0,0),(0,1),(1,1)],'E':[(0,0),(0,0)]}[shape]
    adj={v:set() for e in ends for v in e};tags=[];bad=[]
    def connect(route):
        for u,v in zip(route,route[1:]):
            assert u!=v and v not in adj[u];adj[u].add(v);adj[v].add(u)
    for k,((a,b),length) in enumerate(zip(ends,lengths)):
        if length:
            xs=[(k,0,j) for j in range(1,length)]
            for x in xs:adj[x]=set()
            tags+=xs;bad+=xs[1::2];connect([a,*xs,b])
        else:
            for side,u in enumerate((a,b)):
                xs=[(k,side,j) for j in range(1,R+1)]
                for x in xs:adj[x]=set()
                tags+=xs;bad+=xs[1:4:2];connect([u,*xs])
    return adj,tags,bad


def verify_shape(shape):
    short=range(15);cyc=[0,*range(3,15)]
    if shape=='T':
        cases=[p for p in combinations_with_replacement(short,3) if p.count(1)<=1]
    elif shape=='E':cases=list(combinations_with_replacement(cyc,2))
    else:cases=[(a,s,b) for a,b in combinations_with_replacement(cyc,2) for s in short]
    cases+=([(3,3,15),(3,3,16)] if shape=='T' else [])
    checks=Counter();nodes=0
    for L in cases:
        cycles=([a+b for a,b in combinations(L,2) if a and b] if shape=='T' else
                [L[0],L[-1]])
        if any(v and (v&(v-1))==0 for v in cycles):checks['core cycle']+=1;continue
        adj,tags,bad=core(shape,L,8 if shape=='T' and L==(0,3,3) else 7)
        odd=any(k%2 for k in L)
        nodes+=prove(adj,tags,[],None if odd else bad)
        checks['odd excluded' if odd else 'eligible where required']+=1
        if sum(checks.values())%100==0:
            print(shape,'cases',sum(checks.values()),'last lengths',L,'nodes',nodes,flush=True)
    print(shape,dict(checks),'search nodes',nodes,flush=True)
    return dict(counts=checks,nodes=nodes)


if __name__=='__main__':
    assert __debug__
    path={i: {i-1,i+1}&set(range(5)) for i in range(5)}
    print('line E?E?N excluded, nodes',prove(path,list(range(5)),[(0,True),(2,True),(4,False)],None),flush=True)
    path={i:{i-1,i+1}&set(range(4)) for i in range(4)}
    print('line EEEE excluded, nodes',prove(path,list(range(4)),[(i,True) for i in path],None),flush=True)
    for sh in sys.argv[1:] or 'TBE':verify_shape(sh)
