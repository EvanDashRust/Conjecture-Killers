"""Recover exact construction histories and search for repeatable equal-slope limbs."""
import json
from functools import lru_cache
from pathlib import Path

from live_boundary_joins import BASE,code_graph
from live_pole_growth import find_masks


def history(g,k,required=0):
    n=len(g);adj=[sum(1<<v for v in row) for row in g]
    @lru_cache(maxsize=None)
    def strip(mask):
        if mask.bit_count()==k:
            return () if all(not (mask>>v&1 and mask&adj[v]) for v in range(n)) else None
        for v in range(n):
            if mask>>v&1 and not(required>>v&1) and (support:=mask&adj[v]).bit_count()==2:
                result=strip(mask^(1<<v))
                if result is not None:return result+((v,tuple(i for i in range(n) if support>>i&1)),)
        return None
    steps=strip((1<<n)-1)
    if steps is None:return None
    seeds=sorted(set(range(n))-{v for v,ns in steps});return seeds,steps


def run(k,order,filename=None):
    tokens=(BASE/(filename or f'independent_seed_{k}_{order}.g6')).read_text().splitlines();records=[];wins=[];sparse=[]
    powers=sum(1<<p for p in (4,8,16,32,64,128))
    for token in tokens:
        g=code_graph(token);h=history(g,k);assert h is not None
        records.append(dict(graph6=token,seeds=h[0],steps=h[1]));mat=find_masks(g,order-1)
        for o in range(order):
            for u in range(order):
                if u==o:continue
                s=mat[min(o,u)][max(o,u)]<<2
                lengths=[d for d in range(s.bit_length()) if s>>d&1]
                if any((s<<d)&powers for d in lengths):continue
                hh=history(g,k,1<<o)
                if hh is not None:wins.append(dict(graph6=token,shared=o,near=u,lengths=lengths,seeds=hh[0],steps=hh[1]))
    (BASE/f'bootstrap_extreme_{k}.json').write_text(json.dumps(dict(examples=records,parallel_candidates=wins),indent=2)+'\n')
    print(k,order,len(records),'parallel candidates',len(wins),[w['lengths'] for w in wins[:5]],flush=True)


if __name__=='__main__':
    import sys
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
