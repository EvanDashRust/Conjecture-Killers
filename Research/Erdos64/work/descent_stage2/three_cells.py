"""All local port states left for a unit syndrome on three cells at physical girth >=7.

Central x and exceptional y are dimers, z a singleton. Pair rows occur with
multiplicities xy=2, xz=2, yz=1. The fourth port at y points to an omitted
row with a single selected incidence. Every used Y row is length two or three.
"""
from itertools import combinations, product
from collections import Counter
import json
from pathlib import Path
from weighted_series import cycles

HERE=Path(__file__).resolve().parent


def best_flip(routes):
    # All sites not among the five branch sites are on Y. All free degree
    # slots are assigned crossing edges to fixed exterior vertices, the most
    # favorable choice for preserving maximality of the proposed cut.
    edges=[(u,v) for r in routes for u,v in zip(r,r[1:])]
    n=max(v for e in edges for v in e)+1
    adj=[[] for _ in range(n)]
    for u,v in edges:
        cost=1 if (u<5)==(v<5) else -1
        adj[u].append((v,cost));adj[v].append((u,cost))
    mask=0;gain=0;best=0;ties=0;positive=None
    for i in range(1,1<<n):
        bit=i&-i;v=bit.bit_length()-1
        delta=sum(c*(1-2*int(bool(mask&(1<<w)))) for w,c in adj[v])-(3-len(adj[v]))
        gain+=(-delta if mask&bit else delta);mask^=bit
        if gain>best:best=gain;positive=mask
        if gain==0:ties+=1
    return {'max_gain':best,'nonempty_ties':ties,'improving_sites':[v for v in range(n) if positive and positive>>v&1]}


def main():
    counts=Counter();survivors=[]
    for px,py in product(combinations(range(1,4),1),combinations((1,4,5),1)):
        # Fix edge 0 in the 0-side of both pairs; 5 is y's omitted port.
        leftx={0,*px};lefty={0,*py}
        for lengths in product((2,3),repeat=5):
            routes=[(0,1),(2,3)];fresh=5
            for i,ell in enumerate(lengths):
                if i<=1:a,b=int(i not in leftx),2+int(i not in lefty)
                elif i<=3:a,b=int(i not in leftx),4
                else:a,b=2+int(i not in lefty),4
                routes.append((a,*range(fresh,fresh+ell-1),b));fresh+=ell-1
            lens=sorted({sum(len(p)-1 for e,p in cyc) for cyc in cycles(routes)})
            category='girth<7' if lens[0]<7 else ('C8' if 8 in lens else 'survives')
            counts[category]+=1
            if category=='survives':survivors.append({'routes':routes,'lengths':lens,**best_flip(routes)})
    print('288 private route states',dict(counts),'surviving spectra',dict(Counter(tuple(s['lengths']) for s in survivors)))
    print('most favorable boundary, maximum gain from flipping any interior subset:',dict(Counter(s['max_gain'] for s in survivors)))
    (HERE/'three_cells_result.json').write_text(json.dumps({'counts':dict(counts),'survivors':survivors},indent=1)+'\n')


if __name__=='__main__':main()
