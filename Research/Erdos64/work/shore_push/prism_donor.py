"""Complete the prescribed marked prism support to one six-port incidence donor."""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations
from operator import xor
from pathlib import Path
import argparse
import json
import random
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import graph6,cycles_paths
from marked_four import connected_with_deletions,rooted_flow


def kernel_labels(rows,n):
    piv={}
    for r in rows:
        v=sum(1<<i for i in r)
        while v:
            i=v.bit_length()-1
            if i not in piv:
                piv[i]=v
                break
            v^=piv[i]
        if not v:
            return
    nonpiv=[i for i in range(n) if i not in piv]
    labels=[0]*n
    for i,b in enumerate(nonpiv):
        labels[b]=1<<i
    for i in sorted(piv):
        labels[i]=reduce(xor,(labels[v] for v in range(i) if piv[i]>>v&1),0)
    if all(labels):
        return labels


def sample(m,rng):
    _,K=graph6('E{Sw')
    E=[e for e in K if e not in [(0,1),(2,5)]]
    rs=[list(e) for e in E]+[[2],[5]]+[[] for j in range(9,m)]
    last=rng.choice([i for i in range(m) if i not in (7,8)])
    pi=[6,6]+[j for j in range(7,m) for _ in range(3)]
    rng.shuffle(pi)
    pos=0
    for i,r in enumerate(rs):
        need=(2 if i in (7,8,last) else 3)-len(r)
        r.extend(pi[pos:pos+need]);pos+=need
        if len(set(r))!=len(r):return
    seen=set()
    for r in rs:
        for uv in combinations(sorted(r),2):
            if uv in seen:return
            seen.add(uv)
    cs=[[] for i in range(m)]
    for i,r in enumerate(rs):
        for x in r:cs[x].append(i)
    lx=kernel_labels([r for r in rs if len(r)==3],m)
    if lx is None:return
    ly=kernel_labels([c for c in cs if len(c)==3],m)
    if ly is None:return
    edges=[(x,m+y) for x,c in enumerate(cs) for y in c]
    mates=[(0,1),(m+7,m+8)]
    # A square with one monochromatic edge is impossible. Two mates complete a square
    # exactly when there is a matching of size two between their endpoints.
    if any(a in cs[0] and b in cs[1] for a,b in [(7,8),(8,7)]):return
    if not all(connected_with_deletions(2*m,edges,(v,)) for v in range(2*m)):return
    # rooted_flow's last two sites are the exposed terminals.
    old=[i for i in range(2*m) if i not in (6,m+last)]+[6,m+last]
    ids={v:i for i,v in enumerate(old)}
    rp=lambda e:tuple(ids[u] for u in e)
    flow=rooted_flow(2*m,[rp(e) for e in edges],[rp(e) for e in mates])
    if not flow:return
    return dict(m=m,columns=cs,selected=list(range(6)),ordinary_routing=E,short=[0,1],long=[2,5],
                xmate=[0,1],ymate=[7,8],x_exposed=6,y_exposed=last,xlabels=lx,ylabels=ly,
                all_four_flows=flow,full_palette=min(len(set(lx)),len(set(ly))))


def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('m',type=int);a.add_argument('limit',type=int);a.add_argument('--target',type=int,default=7);a.add_argument('--seed',type=int,default=8020201)
    args=a.parse_args();rng=random.Random(args.seed);best=0
    for step in range(args.limit):
        hit=sample(args.m,rng)
        if hit and hit['full_palette']>best:
            best=hit['full_palette']; hit['seed']=args.seed;hit['step']=step
            print('m',args.m,'step',step,'min palette',best,flush=True)
            (HERE/f'prism_donor_{args.m}.json').write_text(json.dumps(hit,indent=1)+'\n')
            if best>=args.target: return


if __name__=='__main__':main()
