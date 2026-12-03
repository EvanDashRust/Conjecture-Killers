"""Test the even-subgraph interval charge on the small low-degree modules."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json

from live_boundary_joins import BASE,code_graph
from live_pole_growth import find_masks


def score(mask):
    best=None
    for i in range(1,mask.bit_length()):
        if mask>>i&1:
            j=i
            while mask>>(j+1)&1:j+=1
            now=j-2*i-1
            best=now if best is None else max(now,best)
    return best if best is not None else float('-inf')


def charges(g,clean=False):
    ports=tuple(v for v,row in enumerate(g) if len(row)==2)
    if not clean:
        n=len(g);masks=find_masks(g,n-1);pair={(a,b):score(masks[a][b]) for a,b in combinations(ports,2)}
    else:
        pair={};S=set(ports)
        for a,b in combinations(ports,2):
            mask=0
            def visit(v,used,d):
                nonlocal mask
                if v==b:mask|=1<<d;return
                for w in g[v]:
                    if (w not in S or w==b) and not used>>w&1:visit(w,used|1<<w,d+1)
            visit(a,1<<a,0);pair[a,b]=score(mask)
    @lru_cache(maxsize=None)
    def best(p):
        if not p:return 0
        return min(pair[p[0],p[i]]+best(p[1:i]+p[i+1:]) for i in range(1,len(p)))
    return best(ports) if len(ports)%2==0 else None, sum(best(p) for k in range(0,len(ports)+1,2) for p in combinations(ports,k))


def run():
    files=sorted((BASE.parent/'constructions').glob('blocks*.g6'))
    count=Counter();details={}
    for file in files:
        for line in file.read_text().splitlines():
            d,token=line.split();d=int(d)
            if d not in (3,4,5,6):continue
            g=code_graph(token);full=charges(g);clean=charges(g,True)
            count[d,full[1]>=0,clean[1]>=0]+=1;details[token]=[d,full,clean]
    print('counts (ports, unrestricted average nonnegative, clean average nonnegative)',sorted(count.items()),flush=True)
    print('best average numerators',[(d,max(v[1][1] for v in details.values() if v[0]==d),max(v[2][1] for v in details.values() if v[0]==d)) for d in (3,4,5,6)])
    print('nonnegative full matching bounds',[(d,sum(v[1][0]>=0 for v in details.values() if v[0]==d),sum(v[2][0]>=0 for v in details.values() if v[0]==d)) for d in (4,6)])
    for record in details.values():
        for i in (1,2):record[i]=[a if a!=float('-inf') else None for a in record[i]]
    (BASE/'even_block_charge.json').write_text(json.dumps(details,allow_nan=False)+'\n')


if __name__=='__main__':run()
