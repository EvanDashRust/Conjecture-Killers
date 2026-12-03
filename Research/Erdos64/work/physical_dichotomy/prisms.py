"""Exact spectra of weighted cylindrical ladders and finite completion test.

A column record is (rung, upper outgoing rail, lower outgoing rail). Physical
vertices are obtained by subdivision. All rectangle lengths are 2 modulo 4
when the outgoing rail sum is the next rung minus this rung modulo 4.
"""
from itertools import product
from collections import Counter
from pathlib import Path
import json
import sys
from blocks import dyadic

HERE = Path(__file__).resolve().parent


def physical(cols):
    k = len(cols)
    routes = []
    n = 2*k
    for i,(r,a,b) in enumerate(cols):
        j = (i+1) % k
        for u,v,w in [(i,i+k,r),(i,j,a),(k+i,k+j,b)]:
            path = [u,*range(n,n+w-1),v]
            n += w-1
            routes.append(path)
    edges = [(a,b) for p in routes for a,b in zip(p,p[1:])]
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    color = {0:0}
    todo = [0]
    for v in todo:
        for u in sorted(adj[v]):
            if u in color:
                if color[u] == color[v]:
                    return None
            else:
                color[u] = color[v]^1
                todo.append(u)
    return edges, adj, [color[i] for i in range(n)], routes


def winding(cols):
    """Bit i means that physical length i is attainable; exact cyclic DP."""
    all_costs = 0
    for first in (0,1):
        costs = [0,0]
        costs[first] = 1
        for rung,upper,lower in cols:
            a,b = costs
            costs = [(a | b << rung) << upper, (b | a << rung) << lower]
        all_costs |= costs[first]
    return [i for i in range(all_costs.bit_length()) if all_costs >> i & 1]


def rectangle_condition(cols):
    return all((a+b+r-cols[(i+1)%len(cols)][0]) % 4 == 0 for i,(r,a,b) in enumerate(cols))


def transforms(cols):
    k = len(cols)
    for z in (cols,[(r,b,a) for r,a,b in cols]):
        inv = [(z[-i%k][0],*z[(-i-1)%k][1:]) for i in range(k)]
        for t in (z,inv):
            for j in range(k):
                yield tuple(t[j:]+t[:j])


def words(period):
    for rs in product((1,3),repeat=period):
        choices = [[(1,3),(2,2),(3,1)] if r==rs[(i+1)%period] else [(1,1),(3,3)] for i,r in enumerate(rs)]
        for ab in product(*choices):
            cols = [(r,a,b) for r,(a,b) in zip(rs,ab)]
            if tuple(cols) != min(transforms(cols)):
                continue
            if any(period%t==0 and cols==cols[:t]*(period//t) for t in range(1,period)):
                continue
            yield cols


def spectrum_search(max_period, max_cols):
    stats = Counter()
    candidates = []
    for per in range(1,max_period+1):
        for seed in words(per):
            w = Counter(y for c in seed for y in c)
            if w[3]>=w[1]:
                continue
            stats['strict_periods'] += 1
            for k in range(max(3,per),max_cols+1):
                if k%per:
                    continue
                cols = seed * (k//per)
                spec = winding(cols)
                if any(dyadic(z) for z in spec):
                    continue
                instance = physical(cols)
                if not instance:
                    continue
                _,adj,color,_ = instance
                if sum(len(v)==2 and color[i]==0 for i,v in enumerate(adj))%2 or sum(len(v)==2 and color[i]==1 for i,v in enumerate(adj))%2:
                    continue
                assert rectangle_condition(cols)
                candidates.append(dict(seed=seed,k=k,n=len(adj),winding=spec))
                stats['hard_shapes'] += 1
    candidates.sort(key=lambda x: (x['n'],len(x['seed']),x['seed']))
    (HERE/'ladder_shapes.json').write_text(json.dumps(dict(scope=[max_period,max_cols],stats=stats,shapes=candidates),indent=1)+'\n')
    print(dict(stats),'first orders',[x['n'] for x in candidates[:20]])


if __name__ == '__main__':
    spectrum_search(*map(int,sys.argv[1:]))
