"""Separate finite controls for the bounds in direct_unary and moving_chains.

The structural proof does not use the internal-hole check here.
"""
from itertools import combinations, combinations_with_replacement, product
from random import Random
from sys import version_info


def routes(n, edges, x, y):
    adj = [[] for _ in range(n)]
    for a, b, d in edges:
        adj[a].append((b, d))
        adj[b].append((a, d))
    active = [(x, 1 << x, 0)]
    while active:
        u, seen, cost = active.pop()
        if u == y:
            yield cost
        else:
            active.extend((v, seen | (1 << v), cost+d) for v,d in adj[u]
                          if not (seen >> v & 1))


def internal():
    # Enumerate all possible ordinary link sets after the two root-arm
    # parity and independence deductions. Nonhole sites are sorted by
    # attachment mask. The labels of the two hole sites are arbitrary.
    keep = {}
    steps = 0
    for n in range(2, 8):
        s, t = n, n+1
        keep[n] = set()
        for a,b in ((1,1), (2,1), (2,2)):
            for x,y in product(range(4), repeat=2):
                for other in combinations_with_replacement((1,2,3), n-2):
                    types = (x,y)+other
                    outer = [(i,s,a) for i,e in enumerate(types) if e & 1]
                    if len(outer) < 2:
                        continue
                    old = len(outer)
                    outer.extend((i,t,b) for i,e in enumerate(types) if e & 2)
                    if len(outer) < old+2:
                        continue
                    avail = [(i,j,2) for i,j in combinations(range(n), 2)
                             if (i,j) != (0,1) and not types[i] & types[j]]
                    deg0 = [0]*(n+2)
                    for i,j,w in outer:
                        if w == 2:
                            deg0[i] += 1
                            deg0[j] += 1
                    if max(deg0) > 2:
                        continue
                    # At most two ends of an ordinary stretch at each site.
                    for count in range(n-2, min(len(avail), n)+1):
                        for inside in combinations(avail, count):
                            deg = deg0.copy()
                            for i,j,_ in inside:
                                deg[i] += 1
                                deg[j] += 1
                            if max(deg) > 2:
                                continue
                            physical = list(inside)+outer
                            if any(sum(v in (i,j) for i,j,w in physical)+(v < 2)<3
                                   for v in range(n)):
                                continue
                            steps += 1
                            if any(l+d in (4,8) for index,(i,j,d) in enumerate(physical)
                                   for l in routes(n+2, physical[index+1:], i, j)):
                                continue
                            for w in (0,2):
                                costs = set(routes(n+2,physical+[(0,1,w)],s,t))
                                if len({c % 4 for c in costs}) != 1:
                                    continue
                                keep[n].add((a,b,types,w,tuple(sorted(costs))))
    assert keep[2] == {(2,1,(3,3),0,(3,))}
    assert keep[5] == {(2,1,(0,0,2,3,3),0,(3,7,11))}
    assert not any(keep[n] for n in (3,4,6,7))
    print('internal hole, min-degree candidates', steps, 'orders', list(keep.keys()))
    print('surviving profiles', sorted(t for v in keep.values() for t in v))


def layer_arithmetic():
    # Long excursions imply twice each intermediate price vanishes.
    # Thus four central consecutive bypasses already suffice. Apply
    # one common modulus to the ORIGINAL transverse relation and the
    # possibly different second modulus to longitudinal consequences.
    tested = 0
    for g in range(3, 10):
        for d in range(3, 8):
            for p in range(1,4):
                if (2*p)%d:
                    continue
                for a,b,c,e in product(range(4),repeat=4):
                    if a+b == 0 or c+e == 0:
                        continue
                    if (a+b)%g or (c+e)%g or (a-b)%d or (c-e)%d:
                        continue
                    tested += 1
                    # Two adjacent rectangles and their common pole pair.
                    if 2*p+a+b in (4,8) or 2*p+c+e in (4,8):
                        continue
                    if p == 3 and min(a,b,c,e) == 0:
                        continue
                    if any(sum(v==3 for v in row)>=2 or min(row)>1
                           for row in [(p,a,c),(p,b,e)]):
                        continue
                    raise AssertionError((g,d,p,a,b,c,e))
    print('longitudinal arithmetic, residue candidates', tested, 'survivors 0')


def closing():
    # Simulate baseline starts, including slightly varying their costs
    # and arm parities. The test pays both connector lengths at each end.
    rng = Random(6412)
    checked = 0
    for h in range(2, 60):
        D = 1 << (10000*h**4-1).bit_length()
        assert 10000*h**4 <= D < 20000*h**4
        step = D-100*h*h
        for _ in range(200):
            x = [0, step+rng.randrange(2*h+1), 2*step+rng.randrange(2*h+1)]
            c = [rng.randrange(1,h+1) for i in x]
            i,j = next((i,j) for i,j in combinations(range(3),2)
                       if not (x[i]+c[i]+x[j]+c[j])%2)
            deficit = (j-i)*D-(x[j]-x[i]+c[i]+c[j])
            assert not deficit%2 and 24*h*h <= deficit <= D//(8*h)-24*h*h
            assert x[j]-x[i]-4*h >= D//2
            checked += 1
    print('endpoint and connector tests, seed 6412', checked)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    internal()
    layer_arithmetic()
    closing()
    print('PASS. Finite controls only.')
