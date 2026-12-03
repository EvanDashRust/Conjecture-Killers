"""Exact closure of dyadic-free 2-degenerate graphs with 2n-e<=k.

Every 2-degeneracy ordering builds vertices with zero, one or two earlier
neighbors. The potential 2n-e is nondecreasing. One may therefore discard
a prefix precisely when its potential exceeds the requested bound.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys
from time import monotonic
sys.path.insert(0,str(Path(__file__).parents[1]/'reviewer'))
from live_boundary_joins import canonical,code_graph
from live_pole_growth import find_masks


def run(k,stem,seconds,layer_cap):
    current={canonical([set()])};n=1;rows=[];deadline=monotonic()+seconds
    while current:
        hist=Counter();new=set();status=None
        for token in current:
            if monotonic()>deadline:status='unknown-time';break
            g=code_graph(token);w=2*n-sum(map(len,g))//2;hist[w]+=1
            if n>=60:status='unknown-order';break
            emissions=[()] if w+2<=k else []
            if w+1<=k:emissions.extend((i,) for i in range(n))
            ps=[(1<<j)-2 for j in range(2,(n+1).bit_length())]
            table=find_masks(g,max(ps,default=0));bad=sum(1<<s for s in ps)
            emissions.extend((i,j) for i,j in combinations(range(n),2) if not table[i][j]&bad)
            for nbrs in emissions:
                h=[r.copy() for r in g]+[set(nbrs)]
                for i in nbrs:h[i].add(n)
                new.add(canonical(h))
            if len(new)>layer_cap:status='unknown-cap';break
        if status:
            return dict(status=status,k=k,complete_layers=rows,unfinished_order=n,layer_count=len(current))
        rows.append(dict(n=n,counts=dict(sorted(hist.items())),example=next(iter(current))))
        print(k,n,len(current),len(new),flush=True)
        current=new;n+=1
        stem.with_suffix('.json').write_text(json.dumps(dict(status='running',k=k,complete_layers=rows)))
    return dict(status='exhausted',k=k,complete_layers=rows,max_order=n-1)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('k',type=int);ap.add_argument('stem',type=Path)
    ap.add_argument('--seconds',type=int,default=90);ap.add_argument('--layercap',type=int,default=100000)
    args=ap.parse_args();data=run(args.k,args.stem,args.seconds,args.layercap)
    args.stem.with_suffix('.json').write_text(json.dumps(data,indent=2));print(data['status'],data.get('max_order'))
