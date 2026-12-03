"""Bounded pathwidth search keeping all boundary-ended linear forests.

A signature records endpoint pairs and the set of boundary vertices internal
to the paths. The length is the total number of edges. The four-boundary case
can have two disjoint path components; degree sums and endpoint gluing are
therefore exact without assuming independent internal paths.
"""
from itertools import combinations,permutations
from functools import lru_cache
from time import perf_counter
from collections import Counter
import sys

EMPTY=((),0)

@lru_cache(None)
def transfer(signature,size,neighbors):
    """Add all the specified edges between old terminals and new vertex size."""
    components,inside=signature
    pairs=list(components)
    for x in neighbors:
        a,b=x,size
        if inside & ((1<<a)|(1<<b)):return None
        hitA=next((p for p in pairs if a in p),None)
        hitB=next((p for p in pairs if b in p),None)
        if hitA and hitA==hitB:return 'cycle' if len(pairs)==1 else None
        if hitA:
            pairs.remove(hitA);inside|=1<<a
            a=hitA[0]+hitA[1]-a
        if hitB:
            pairs.remove(hitB);inside|=1<<b
            b=hitB[0]+hitB[1]-b
        pairs.append((min(a,b),max(a,b)))
    return tuple(sorted(pairs)),inside

@lru_cache(None)
def remap(key,kept):
    parts,inner=key
    for a,b in parts:
        if a not in kept or b not in kept:return None
    new=tuple(sorted(tuple(sorted((kept.index(a),kept.index(b)))) for a,b in parts))
    mask=sum(1<<j for j,u in enumerate(kept)if inner>>u&1)
    return new,mask

@lru_cache(None)
def degree_orders(ds):
    target=tuple(sorted(ds))
    return tuple(p for p in permutations(range(len(ds))) if tuple(ds[j] for j in p)==target)

def canonical(ds,fs):
    orders=degree_orders(ds)
    return tuple(sorted(ds)),min(tuple(sorted((remap(key,order),x) for key,x in fs.items()))
                    for order in orders)

@lru_cache(None)
def splits(N):
    return tuple(p for k in (0,1,2) for p in combinations(N,k))

def step(state,neigh,width,target,allow_high):
    ds,fs=state;n=len(ds);ns=len(neigh)
    deg=[d+(i in neigh) for i,d in enumerate(ds)]+[ns]
    if not allow_high and max(deg,default=0)>3:return []
    required=tuple(i for i,d in enumerate(deg) if d<3)
    if len(required)>width:return []
    optional=tuple(i for i,d in enumerate(deg) if d>=3)
    keep=[required] if not allow_high else [required+sel for k in range(width-len(required)+1)
                    for sel in combinations(optional,k)]
    masks=(2<<target)-1
    dyadic=sum(1<<k for k in (4,8,16,32,64) if k<=target)
    new={}
    for key,lens in [(EMPTY,1),*fs]:
        for p in splits(neigh):
            dst=transfer(key,n,p)
            if dst is None or dst==EMPTY:continue
            vals=(lens<<len(p))&masks
            if not vals:continue
            if dst=='cycle':
                if vals&dyadic:return []
                continue
            new[dst]=new.get(dst,0)|vals
    records=[]
    for kept in keep:
        projection={}
        for key,vals in new.items():
            r=remap(key,kept)
            if r is not None:projection[r]=projection.get(r,0)|vals
        newdegrees=tuple(min(3,deg[i]) for i in kept)
        after=canonical(newdegrees,projection)
        records.append((after,kept))
    return records

def search(width,target,allow_high,maxstates,maxdepth):
    init=((),())
    seen={init};layer=[init];start=perf_counter()
    for depth in range(1,maxdepth+1):
        nxt=[]
        for state in layer:
            n=len(state[0])
            for k in range(n+1):
                for neigh in combinations(range(n),k):
                    for after,keep in step(state,neigh,width,target,allow_high):
                        if after==init:
                            print('found at',depth,'seen',len(seen),flush=True);return True
                        if after not in seen:
                            seen.add(after);nxt.append(after)
                            if len(seen)>maxstates:
                                print('state bound',depth,len(seen),flush=True);return None
        layer=nxt
        print(depth,len(nxt),len(seen),round(perf_counter()-start,2),flush=True)
        if not layer:print('EXHAUSTED',flush=True);return False
    print('depth bound',len(layer),flush=True)

if __name__=='__main__':
    search(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='all',int(sys.argv[4]),int(sys.argv[5]))
