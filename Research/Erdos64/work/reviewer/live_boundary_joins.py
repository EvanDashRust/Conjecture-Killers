"""Allow ordinary internal vertices to participate in three independent joins."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
import json
from pathlib import Path
import sys

BASE=Path(__file__).parent
sys.path.insert(0,str(BASE.parent/'constructions'))
from fused import bits,code_graph,paths,tag
from two_blocks import combine
sys.path.insert(0,str(BASE.parent/'structural'/'deps'))
import igraph
from balanced40 import pack
from two_defects import has_cycle

SMALL=('Bw','FANTO','FCS~?','GCQbeW','GCQeJo','N???GgIcAOEAIA`OGS?')
POW=sum(1<<x for x in [4,8,16,32,64])
PAIR=((0,1,2),(0,2,1),(1,2,0))


def canonical(g):
    raw=igraph.Graph(len(g),[(u,v) for u,row in enumerate(g) for v in row if u<v]);can=raw.permute_vertices(raw.canonical_permutation())
    return pack([sum(1<<v for v in can.neighbors(u)) for u in range(len(g))])


@lru_cache(maxsize=None)
def bad(a,b,delta):
    x=a
    while x:
        y=x&-x;x^=y
        if b<<(delta+y.bit_length()-1)&POW:return True
    return False


def orbits(g):
    seen=set();out=[]
    raw=igraph.Graph(len(g),[(u,v) for u,row in enumerate(g) for v in row if u<v]);actions=raw.automorphism_group()
    for triple in permutations(range(len(g)),3):
        if triple in seen:continue
        orbit=[triple];seen.add(triple)
        for old in orbit:
            for action in actions:
                new=tuple(action[z] for z in old)
                if new not in seen:seen.add(new);orbit.append(new)
        key=tuple(paths(g,triple[i],triple[j],triple[k]) for i,j,k in PAIR)
        degrees=tuple(len(g[v]) for v in triple)
        out.append((triple,degrees,key))
    return out


def run():
    items=[(code_graph(x),x) for x in SMALL]
    states=[orbits(g) for g,c in items]
    print('boundary profile counts',list(map(len,states)),flush=True)
    seen=set();accepted=Counter();tested=0;survivors=0;records={}
    for i,(a,codea) in enumerate(items):
        for j in range(i,len(items)):
            b,codeb=items[j]
            for x,dx,pa in states[i]:
                for y,dy,pb in states[j]:
                    if sum(z==2 for z in dx+dy)<3:continue
                    for offsets in product((0,1),repeat=3):
                        tested+=1
                        for k,(s,t,other) in enumerate(PAIR):
                            l,r=pa[k];u,v=pb[k];d=offsets[s]+offsets[t]
                            if (bad(l,u|v,d) or bad(r,u,d) or offsets[other] and bad(r,v,d)):break
                        else:
                            survivors+=1
                            joins=[(h,h,o) for h,o in enumerate(offsets)]
                            g=combine(a,b,x,y,joins)
                            degrees=[len(row) for row in g]
                            if min(degrees)<2:continue
                            ports=degrees.count(2)
                            if ports>3:continue
                            key=canonical(g)
                            if key in seen:continue
                            masks=[sum(1<<v for v in row) for row in g]
                            assert all(not has_cycle(masks,1<<s) for s in range(2,len(g).bit_length()))
                            seen.add(key);accepted[ports,len(g)]+=1
                            records[key]={'order':len(g),'ports':ports,'left':codea,'right':codeb,'left_boundary':x,'right_boundary':y,'offsets':offsets}
            print('through',i,j,'tested',tested,'survivors',survivors,'representatives',dict(accepted),flush=True)
    (BASE/'live_boundary_joins.json').write_text(json.dumps(records,indent=2)+'\n')


if __name__=='__main__':run()
