"""Exact bounded-frontier search for cubic graphs with no short dyadic cycle.

Old frontier size is at most three. A new simple path using the newly added
vertex contains at most one positive-length old path segment: two such
segments would have four distinct old boundary vertices as endpoints.
"""
from itertools import combinations,permutations
from collections import Counter
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import sys,json

def permute(ds,entries,p):
    n=len(ds)
    inv=[0]*n
    for new,old in enumerate(p):inv[old]=new
    ret=[]
    for a,b,m,s in entries:
        x,y=sorted((inv[a],inv[b]))
        mask=sum(1<<inv[j] for j in range(n) if m>>j&1)
        ret.append((x,y,mask,s))
    return tuple(ds[j] for j in p),tuple(sorted(ret))

def canonical(ds,entries):
    return min(permute(ds,entries,p) for p in permutations(range(len(ds))))

def add(state,wires,exponents,pathsmax,noncubic=False,width=3):
    ds,entries=state;n=len(ds);sel={i for i in range(n) if wires>>i&1};x=n
    deg=[d+(i in sel) for i,d in enumerate(ds)]+[len(sel)]
    if not noncubic and max(deg)>3:return []
    old={(a,b,m):s for a,b,m,s in entries}
    ext=dict(old)
    pathsmask=(2<<pathsmax)-1
    def grow(a,b,m,s):
        if a>b:a,b=b,a
        s&=pathsmask
        if s:ext[a,b,m]=ext.get((a,b,m),0)|s
    for u in sel:grow(u,x,(1<<u)|(1<<x),2)
    for u,v in combinations(sel,2):grow(u,v,(1<<u)|(1<<v)|(1<<x),4)
    for (a,b,m),s in old.items():
        if a in sel and b in sel and (s<<2)&exponents:return []
        for head,near in ((a,b),(b,a)):
            if near not in sel:continue
            mx=m|(1<<x)
            grow(head,x,mx,s<<1)
            for w in sel:
                if (m>>w)&1==0:grow(head,w,mx|(1<<w),s<<2)
    mandatory=tuple(i for i,d in enumerate(deg) if d<3)
    if len(mandatory)>width:return []
    if noncubic:
        optional=[i for i,d in enumerate(deg) if d>=3]
        sets=(mandatory+os for k in range(width+1-len(mandatory))
              for os in combinations(optional,k))
    else:sets=(mandatory,)
    ret=[]
    for keep in sets:
        ind={u:i for i,u in enumerate(keep)};prop={}
        for (a,b,m),s in ext.items():
            if a not in ind or b not in ind:continue
            new=sum(1<<i for i,u in enumerate(keep) if m>>u&1)
            v,w=sorted((ind[a],ind[b]))
            prop[v,w,new]=prop.get((v,w,new),0)|s
        ret.append((canonical(tuple(min(deg[u],3) for u in keep),
                        tuple((*k,s) for k,s in prop.items())), tuple(keep)))
    return ret

def run(target,limit,noncubic=False):
    exp=sum(1<<l for l in range(4,target+1) if l&(l-1)==0)
    init=((),())
    seen={init}
    new=[init]
    start=perf_counter()
    transitions=0
    for depth in range(1,limit+1):
        succ=[]
        for state in new:
            for w in range(1<<len(state[0])):
                for after,keep in add(state,w,exp,target-2,noncubic):
                    transitions+=1
                    if after==init:
                        print('FINISHED counterexample to bounded target at depth',depth,flush=True)
                        return True
                    if after not in seen:
                        seen.add(after);succ.append(after)
        new=succ
        print('d',depth,'new',len(new),'total',len(seen),'transitions',transitions,
            'seconds',round(perf_counter()-start,2),flush=True)
        if not new:
            print('FIXPOINT; no graph in class',flush=True)
            return False
    print('partial frontier',len(new))
    return None

if __name__=='__main__':
    target=int(sys.argv[1]);depth=int(sys.argv[2])
    run(target,depth,len(sys.argv)>3 and sys.argv[3]=='noncubic')
