"""Search bounded-treewidth graphs by edge-disjoint joins on a common bag.
The bag has k+1 vertices. Forgetting needs degree three and replaces the
forgotten vertex with a spare isolated vertex in the bag. All states are
closed under simultaneous relabelling of the bag."""
from functools import lru_cache
from itertools import combinations,permutations
from collections import defaultdict,deque
from time import perf_counter
from forest_search import EMPTY,canonical,remap
from fused import sumsets
import sys

@lru_cache(None)
def union_patterns(sa,sb):
    pa,ma=sa;pb,mb=sb
    ea=sum(1<<i for pair in pa for i in pair)
    eb=sum(1<<i for pair in pb for i in pair)
    if ma & (mb|eb) or mb & ea:return None
    inside=ma|mb|(ea&eb)
    roots={}
    def find(i):
        while roots.get(i,i)!=i:i=roots[i]
        return i
    for a,b in pa+pb:
        x,y=find(a),find(b)
        if x!=y:roots[y]=x
        if x not in roots:roots[x]=x
    ends=defaultdict(list)
    for i in set(i for pair in pa+pb for i in pair):
        if (ea^eb)>>i&1:ends[find(i)].append(i)
        else:ends[find(i)]+= []
    closed=[len(v)==0 for v in ends.values()]
    if any(closed):return 'cycle' if len(closed)==1 else None
    sig=tuple(sorted(tuple(sorted(p))for p in ends.values()))
    return sig,inside

@lru_cache(None)
def edge_mask(fs):
    pairs=0
    for ((ps,inside),s) in fs:
        if s&2:
            assert len(ps)==1 and not inside
            a,b=ps[0]
            pairs|=1<<(b*(b-1)//2+a)
    return pairs

@lru_cache(None)
def sums(a,b):return sumsets(a,b)

@lru_cache(None)
def orientations(state):
    ds,fs=state
    return { (tuple(ds[i] for i in pp),tuple(sorted((remap(key,pp),s)for key,s in fs)))
             for pp in permutations(range(len(ds)))}

def overlay(a,b,target,cubic,raw=False):
    ds=tuple(x+y for x,y in zip(a[0],b[0]))
    if cubic and max(ds)>3:return None
    ds=tuple(min(3,d) for d in ds)
    if edge_mask(a[1])&edge_mask(b[1]):return None
    m=(2<<target)-1
    dyadic=sum(1<<k for k in (4,8,16,32) if k<=target)
    result=dict(a[1])
    for k,v in b[1]:result[k]=result.get(k,0)|v
    for ka,va in a[1]:
        for kb,vb in b[1]:
            dest=union_patterns(ka,kb)
            if dest is None:continue
            vals=sums(va,vb)&m
            if dest=='cycle':
                if vals&dyadic:return None
            elif vals:result[dest]=result.get(dest,0)|vals
    return (ds,result) if raw else canonical(ds,result)

def forget(state,index,raw=False):
    ds,fs=state;n=len(ds)
    kept=tuple(i for i in range(n)if i!=index)
    new={}
    for key,val in fs:
        nk=remap(key,kept)
        if nk is not None:new[nk]=new.get(nk,0)|val
    ds=tuple(ds[i]for i in kept)+(0,)
    return (ds,new) if raw else canonical(ds,new)

def dominates(a,b):
    # Called only when sorted degrees and direct graph match in this labelling.
    ab=dict(b[1])
    return all((v & ~ab.get(k,0))==0 for k,v in a[1])

def go(n,target,cubic,limit,timeout):
    init=canonical((1,1)+(0,)*(n-2),{(((0,1),),0):2})
    queue=deque([init]);allstates=[init];seen={init};group=defaultdict(list)
    group[init[0],edge_mask(init[1])].append(init)
    start=perf_counter();joined=0
    def add(state):
        if state is None or state in seen or max(state[0])==0:return
        seen.add(state)
        key=state[0],edge_mask(state[1])
        if any(dominates(o,state)for o in group[key]):return
        group[key].append(state);queue.append(state);allstates.append(state)
    index=0
    while queue:
        st=queue.popleft()
        if all(d in (0,3) for d in st[0]):
            print('FINISHED nonisolated all cubic',index,len(allstates),flush=True);return True
        for i,d in enumerate(st[0]):
            if d>=3:add(forget(st,i))
        # Only earlier states are needed by symmetry; the later one's turn
        # will revisit each possible pairing. The zero state adds no edges.
        for other in allstates[:index+1]:
            if cubic and sum(st[0])+sum(other[0])>n*3:continue
            for ob in orientations(other):
                joined+=1
                add(overlay(st,ob,target,cubic))
        index+=1
        if index%20==0 or not queue:print('processed',index,'accepted',len(allstates),'seen',len(seen),'pairs',joined,'seconds',round(perf_counter()-start,2),flush=True)
        if len(allstates)>limit or perf_counter()-start>timeout:
            print('budget',flush=True);return None
    print('EXHAUSTED',flush=True);return False

if __name__=='__main__':go(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic',int(sys.argv[4]),int(sys.argv[5]))
