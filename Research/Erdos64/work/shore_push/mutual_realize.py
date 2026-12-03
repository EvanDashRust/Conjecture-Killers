"""Realize a fixed simultaneous type table; distinguish rank and short-cycle obstructions."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import argparse,json,random

HERE=Path(__file__).resolve().parent


def vertices(table):
    return [(3,tuple(ns)) for ns in table['port3']]+[(4,tuple(table['port4']))]+[
        (p,tuple(ns)) for p,ns,count in table['ordinary'] for _ in range(count)]


def rank(vals):
    basis={}
    for v in vals:
        while v:
            j=v.bit_length()-1
            if j not in basis:
                basis[j]=v
                break
            v^=basis[j]
    return len(basis)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--table',type=Path,default=HERE/'mutual_types.json')
    p.add_argument('--tries',type=int,default=5000)
    p.add_argument('--seed',type=int,default=6403)
    args=p.parse_args()
    data=json.loads(args.table.read_text())['tables']
    X,Y=[vertices(data[s]) for s in 'XY']
    m=len(X)
    assert m==len(Y)
    left,right=defaultdict(list),defaultdict(list)
    for i,(q,ps) in enumerate(X):
        for z in ps:left[q,z].append(i)
    for j,(z,qs) in enumerate(Y):
        for q in qs:right[q,z].append(j)
    assert left.keys()==right.keys() and all(len(left[p])==len(right[p]) for p in left)
    rng=random.Random(args.seed)
    stats=Counter()
    best=None
    for attempt in range(args.tries):
        cols=[0]*m
        for p in sorted(left):
            vals=right[p][:]
            rng.shuffle(vals)
            for i,j in zip(left[p],vals):
                cols[i]|=1<<j
        r=rank(cols)
        stats['rank_'+str(r)]+=1
        if r<m:continue
        squares=sum((w.bit_count()*(w.bit_count()-1))//2 for i,j in combinations(range(m),2)
                    for w in [cols[i]&cols[j]])
        # A physical square using both mates needs two crossing port adjacencies;
        # the six ports have no crossing edges under the prescribed type tables.
        primary=(squares,attempt)
        if best is None or primary<best[0]:
            best=(primary,cols)
        if squares==0:
            break
    print('m',m,'rank histogram',dict(stats),'best',None if best is None else best[0])
    if best:
        key,cols=best
        out=dict(order_per_class=m,seed=args.seed,attempt=key[1],crossing_squares=key[0],
                 xlabels=[p for p,_ in X],ylabels=[p for p,_ in Y],
                 cols=[[j for j in range(m) if c>>j&1] for c in cols])
        (HERE/'mutual_realization.json').write_text(json.dumps(out,indent=1)+'\n')


if __name__=='__main__':
    main()
