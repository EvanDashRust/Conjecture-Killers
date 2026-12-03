"""Enumerate extremal forests by their rooted dynamic-programming profiles."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys
import forest_trees67 as shapes
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'constructions'))
import apex_packing_few_centers as center

def run():
    shapes.merge=center.merge
    shapes.NEG=center.NEG
    best,recipes=shapes.catalog(6,254)
    @lru_cache(None)
    def gen(k):
        ans=set()
        for cs in recipes[k]:
            if best[k]!=1+sum(best[c] for c in cs):continue
            for row in product(*(gen(c) for c in cs)):ans.add(tuple(sorted(row)))
        return ans
    count,forest,whole=center.run(6,254)
    assert count==34
    # A disconnected 34-vertex forest would have a partition attaining that size.
    partitions=[(l,p,a,q) for (l,p),a in whole.items() if l<6
                for (j,q),b in forest.items() if j+l==6 and p+q<=254 and a+b==34]
    assert not partitions,partitions
    out={}
    for k in best:
        if k[0]!=5 or center.merge([k],True,True)[0]>254 or best[k]!=33:continue
        for r in gen(k):
            g=shapes.graph((r,));out.setdefault(shapes.canon(g),g)
    return list(out.values())

def quality(g, leaf_reward,branch_reward):
    def go(u,parent):
        ch=[go(v,u) for v in g[u] if v!=parent]
        base=sum(q[0]for q in ch)
        d=len(g[u]);a=sorted([p-b for b,p,c in ch if p>-1000],reverse=True)
        t=[c-b for b,p,c in ch if c>-1000]
        port=(leaf_reward if d==1 else 0) if d<=2 else -1000
        mid=branch_reward if d>2 else 0
        full=base+max([0]+([64+t[0]+port] if len(t)==1 and d<=2 else [64+max(t)+port] if t and d<=2 else [])+([64+sum(a[:2])+mid] if len(a)>=2 else []))
        return full,base+port if d<=2 else -1000,base+max(a)+mid if a else -1000
    return go(0,-1)[0]
if __name__=='__main__':
    trees=run()
    profiles=Counter()
    ok=[]
    for g in trees:
        q=tuple(quality(g,a,b)-512 for a,b in ((1,0),(-1,0),(0,-1)))
        profiles[q]+=1
        if q[0]==2 and q[1]==-2:ok.append(g)
    print('tree count',len(trees),'profiles(maxLeaf,-minLeaf,-minBranch)',profiles,'survivors',len(ok))
    Path(__file__).with_name('forest7_residual.json').write_text(json.dumps(ok))
