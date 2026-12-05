"""Exact infinitely repeated partial two-rail blocks. No identification of rail vertices."""
import argparse
import itertools
import math
from collections import Counter


def dyadic(x):
    return x >= 4 and x & (x - 1) == 0


def repeated_pair_banned(n, difference):
    """Different copies give length 2+2kn+difference, k>=1."""
    start = 2 + 2 * n + difference
    power = 4
    while power < start:
        power *= 2
    residues = set()
    while power % (2*n) not in residues:
        residue = power % (2*n)
        if (power-start) % (2*n) == 0:
            return True
        residues.add(residue)
        power *= 2
    return False


def partial_blocks(n, minimum):
    bad = {d for d in range(-2*n, 2*n+1) if repeated_pair_banned(n, d)}
    if 0 in bad:
        return
    def visit(x, used, points):
        if len(points) + n-x < minimum:
            return
        if x == n:
            yield tuple(points)
            return
        yield from visit(x+1, used, points)
        for y in range(n):
            if used & (1 << y):
                continue
            for u,v in points:
                dist = x-u + abs(y-v)
                diff = x+y-u-v
                if (dyadic(2+dist) or diff in bad or -diff in bad
                        or (y < v and (2-dist) % 4)):
                    break
            else:
                points.append((x,y))
                yield from visit(x+1, used | (1 << y), points)
                points.pop()
    yield from visit(0, 0, [])


def graph(n, points):
    adj = [set() for _ in range(2*n)]
    def link(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for start in (0,n):
        for i in range(n-1):
            link(start+i,start+i+1)
    for x,y in points:
        link(x,n+y)
    return adj


def paths(adj, s, t, forbidden=0):
    def step(v, mask, length):
        if v == t:
            yield length,mask
            return
        for w in adj[v]:
            if (1 << w) & (mask | forbidden) == 0:
                yield from step(w,mask | (1 << w),length+1)
    yield from step(s,1 << s,0)


def internal_dyadic(adj):
    for u,neighbors in enumerate(adj):
        for v,w in itertools.combinations(neighbors,2):
            # Pick u as the least vertex of the cycle.
            if v>u and w>u and any(dyadic(l+2) for l,_ in paths(adj,v,w,(2<<u)-1)):
                return True
    return False


def turn_and_through(n,adj):
    a,b,c,d = 0,n,n-1,2*n-1
    near = {l for l,_ in paths(adj,a,b)}
    far = {l for l,_ in paths(adj,c,d)}
    costs = set()
    for end,other in ((c,d),(d,c)):
        for l,mask in paths(adj,a,end,(1<<b)|(1<<other)):
            costs.update(l+m+2 for m,_ in paths(adj,b,other,mask))
    return {s+t+2 for s in near for t in far}, costs


def semigroup_dyadic(offsets, costs):
    divisor = math.gcd(*costs)
    power = 4
    while power < divisor:
        for b in offsets:
            limit = power-b
            if limit < 0:
                continue
            reachable = [True]+[False]*limit
            for i in range(1,limit+1):
                reachable[i] = any(c<=i and reachable[i-c] for c in costs)
            if reachable[limit]:
                return True
        power *= 2
    # From here powers mod divisor lie in their eventual cycle.
    residues = set()
    while power % divisor not in residues:
        residues.add(power % divisor)
        power *= 2
    return any(b % divisor in residues for b in offsets)


def audit(n,minimum):
    counts = Counter()
    for points in partial_blocks(n,minimum):
        counts['surviving pair tests'] += 1
        adj = graph(n,points)
        if internal_dyadic(adj):
            counts['internal dyadic'] += 1
            continue
        offsets,costs = turn_and_through(n,adj)
        if semigroup_dyadic(offsets,costs):
            counts['cross-block dyadic'] += 1
            continue
        counts['infinite avoidance'] += 1
        if counts['infinite avoidance']==1:
            print('first avoiding band',n,points,'offsets',sorted(offsets),'costs',sorted(costs),flush=True)
    print(n,minimum,dict(counts),flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders',nargs='+',type=int)
    parser.add_argument('--at-half',action='store_true')
    args = parser.parse_args()
    for n in args.orders:
        audit(n,(n+1)//2 if args.at_half else n//2+1)
