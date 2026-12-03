"""Literal hitting-set check on the abelian patch cases at the fourteen-sheet boundary."""
from collections import Counter
from functools import cache
from itertools import product
import json
from pathlib import Path
from abelian_patch import BAD, TREE, CHORDS, LIMIT


def physical(lat):
    a,b,c,d,e,f=lat
    sheets=list(product(range(a),range(d),range(f)))
    pos={v:i for i,v in enumerate(sheets)}
    def reduce(x,y,z):
        q,x=divmod(x,a)
        y-=q*b
        z-=q*c
        q,y=divmod(y,d)
        return x,y,(z-q*e)%f
    adj=[[] for _ in range(6*len(sheets))]
    types=[]
    for edge in TREE+CHORDS:
        u,v=edge
        shift=tuple(int(edge==z) for z in CHORDS)
        for j,h in enumerate(sheets):
            k=pos[reduce(*(x+y for x,y in zip(h,shift)))]
            x=u*len(sheets)+j
            y=v*len(sheets)+k
            idx=len(types)
            types.append(BAD.index(edge) if edge in BAD else -1)
            adj[x].append((y,idx))
            adj[y].append((x,idx))
    return adj,types


def check(lat,limits):
    adj,types=physical(lat)
    roles=[sum(1<<j for j,t in enumerate(types) if t==i) for i in range(len(limits))]
    budgetedges=sum(mask for mask,n in zip(roles,limits) if n)
    constraints=set()
    def dfs(root,v,seen,edges,length):
        for w,i in adj[v]:
            if w==root and length+1 in (4,8,16):
                constraints.add((edges|1<<i)&budgetedges)
            elif w>root and length+1<16 and not seen>>w&1:
                dfs(root,w,seen|1<<w,edges|1<<i,length+1)
    for u in range(len(adj)):
        dfs(u,u,1<<u,0,0)
    sorted_masks=sorted(constraints,key=lambda s:(s.bit_count(),s))
    masks=[]
    for s in sorted_masks:
        if not any(t&s==t for t in masks):
            masks.append(s)
    @cache
    def search(picked):
        avail=0
        for r,bound in zip(roles,limits):
            if (r&picked).bit_count()<bound:
                avail|=r
        active=[c&avail for c in masks if not c&picked]
        if not active:
            return picked
        branch=min(active,key=int.bit_count)
        while branch:
            bit=branch&-branch
            branch^=bit
            found=search(picked|bit)
            if found is not None:
                return found
        return None
    hit=search(0)
    return {'nodes':search.cache_info().currsize,'cuts':len(masks),'hit':None if hit is None else [j for j in range(len(types)) if hit>>j&1]}


def main():
    info=json.loads(Path(__file__).with_name('abelian_patch.json').read_text())
    budgets={14:LIMIT,8:(0,1,1,1,1),6:(3,0,0,0,0)}
    output=[]
    for n,lat,options in info['survivors']:
        if n in budgets and list(budgets[n]) in options:
            output.append(dict(n=n,lat=lat,limits=budgets[n],**check(lat,budgets[n])))
    print(Counter((r['n'],r['hit'] is None) for r in output))
    print('nodes',sum(r['nodes'] for r in output))
    Path(__file__).with_suffix('.json').write_text(json.dumps(output,separators=(',',':'))+'\n')


if __name__=='__main__':main()
