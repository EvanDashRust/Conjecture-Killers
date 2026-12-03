"""Exact path-decomposition search with six temporary slots and no domination.

The state uses at most five active slots between successive introductions.
Actual isolated active vertices are distinguished from unused placeholders by
their count; all degree-zero slots are interchangeable.
"""
from collections import deque
from itertools import combinations
from time import perf_counter
import native_tree,sys
from native_tree import Algebra


def run(width,target,cubic,cap,sec):
    # Use six slots for small-width calibration as well.
    n=6;alg=Algebra(n,target,True);lib=native_tree.lib
    empty=(0,alg.empty);ids={empty:0};states=[empty];children=[];edges=0;start=perf_counter()
    layer_end=1;depth=0
    for i,(nz,s) in enumerate(states):
        ds=alg.degrees(s)
        zeros=[v for v,d in enumerate(ds) if d==0]
        active=tuple(v for v,d in enumerate(ds) if d)+tuple(zeros[:nz])
        x=zeros[nz];eligible=active+(x,)
        reached=set()
        for k in range(min(len(active),3 if cubic else width)+1):
            for ns in combinations(active,k):
                if cubic and any(ds[v]==3 for v in ns):continue
                stem=alg.star(x,ns)
                degrees=tuple(k if v==x else ds[v]+int(v in ns) for v in range(n))
                req=tuple(v for v in eligible if degrees[v]<3)
                if len(req)>width:continue
                opt=tuple(v for v in eligible if degrees[v]>=3)
                reqmask=sum(1<<v for v in req);zc=sum(degrees[v]==0 for v in req)
                maxextra=0 if cubic else min(width-len(req),len(opt))
                for t in range(maxextra+1):
                    for extra in combinations(opt,t):
                        kept=reqmask|sum(1<<v for v in extra)
                        if not lib.project_keep(s,stem,kept,int(cubic),alg.output):continue
                        after=(zc,alg.output.raw)
                        if after==empty:
                            print('COMPLETION',i,depth+1,flush=True);return
                        idx=ids.get(after)
                        if idx is None:idx=len(states);ids[after]=idx;states.append(after)
                        reached.add(idx)
        children.append(tuple(reached));edges+=len(reached)
        if i+1==layer_end:
            depth+=1;layer_end=len(states)
            print(depth,len(states),edges,round(perf_counter()-start,2),flush=True)
        if len(states)>cap or perf_counter()-start>sec:
            print('BUDGET LIMITED',i,len(states),flush=True);return
    print('EXHAUSTED',len(states),edges,flush=True)
    indeg=[0]*len(states)
    for row in children:
        for v in row:indeg[v]+=1
    queue=deque(i for i,d in enumerate(indeg)if d==0);long=[0]*len(states);count=0
    while queue:
        u=queue.popleft();count+=1
        for v in children[u]:
            long[v]=max(long[v],long[u]+1);indeg[v]-=1
            if indeg[v]==0:queue.append(v)
    print('acyclic states',count,'of',len(states),'max prefix if acyclic',max(long),flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='cubic',int(sys.argv[4]),int(sys.argv[5]))
