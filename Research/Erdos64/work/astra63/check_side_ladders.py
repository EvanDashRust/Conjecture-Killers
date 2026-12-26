"""Checks of integer overlap and simple rail turns in side_ladders.md."""
from itertools import combinations, product
from random import Random

rng = Random(640102)


def overlap():
    n = different = 0
    for f in range(1,11):
        for k in range(1,8):
            w = f*k
            for shift in range(-w,w+1):
                for jump in (-w,1-w,0,w-1,w):
                    starts = [0,shift,shift+jump]
                    prices = {s+j*f for s in starts for j in range(k+1)}
                    assert max(b-a for a,b in zip(sorted(prices),sorted(prices)[1:])) <= f
                    filled = {p+delta for p in prices for delta in range(f)}
                    assert filled == set(range(min(starts),max(starts)+w+f))
                    different += len({x % f for x in starts}) > 1
                    n += 1
    print("overlaps",n,"more than one residue",different)


def traverse(ranks, prices, x, y):
    # Keep actual unit-distance sites for all the turns on the rails.
    walk = [('x', x[0])]
    left = True
    for i in ranks:
        label, rail = ('x', x) if left else ('y', y)
        target, other = ('y', y) if left else ('x', x)
        assert walk[-1][0] == label
        step = 1 if left else -1
        walk += [(label,z) for z in range(walk[-1][1]+step,rail[i]+step,step)]
        walk += [('rung',i,z) for z in range(1,prices[i])]
        walk += [(target,other[i])]
        left = not left
    assert left
    walk += [('x',z) for z in range(walk[-1][1]+1,x[-1]+1)]
    assert walk[0]==('x',x[0]) and walk[-1]==('x',x[-1])
    assert len(walk) == len(set(walk))
    return len(walk)-1


def sections():
    turns = cluster = 0
    for n in range(4,13):
        x = sorted(rng.sample(range(0,4*n),n))
        y = sorted(rng.sample(range(6*n,11*n),n),reverse=True)
        costs = [rng.randrange(3,20) for _ in range(n)]
        for k in range(2,n,2):
            for sel in combinations(range(1,n-1),k):
                price = traverse(sel,costs,x,y)
                pure = sum(costs[i] for i in sel)
                assert 0<=price-pure<=x[-1]-x[0]+y[0]-y[-1]
                turns += 1
                for lo,hi in combinations(range(1,n-1),2):
                    before = [i for i in sel if i < lo]
                    after = [i for i in sel if i > hi]
                    mid = [i for i in sel if lo <= i <= hi]
                    if not mid or len(mid)==hi-lo+1:
                        continue
                    alt = before+list(range(lo,lo+len(mid)))+after
                    other = traverse(alt,costs,x,y)-sum(costs[i] for i in alt)
                    width = x[hi]-x[lo]+y[lo]-y[hi]
                    assert abs(price-pure-other) <= 2*width
                    cluster += 1
    print("physical section choices",turns,"cluster moves",cluster)


def disjoint():
    events = repeated = 0
    # First y to last x, replace one interval in each intervening
    # hull. Cross pairs on the last approach in alternating order.
    for m in range(1,6):
        for which in product(range(3),repeat=m):
            for subset in product((False,True),repeat=3):
                walk = [0]
                for j,i in enumerate(which):
                    x,y = 20*j+2+i,20*j+12-i
                    walk += list(range(walk[-1]+1,x+1))
                    walk += [('jump',j),y]
                base = 20*m
                for j,take in enumerate(subset):
                    x = base+5*j
                    if take:
                        walk += list(range(walk[-1]+1,x+1))
                        y = base+50-5*j
                        walk += [('a',j),y,y-1,y-2,('b',j),x+2]
                walk += list(range(walk[-1]+1,base+20))
                for gap in (0,3):
                    circuit = walk+[('outer',0)]
                    circuit += [('z',u) for u in range(gap+1)]
                    circuit += [('outer',1)]
                    assert len(set(circuit)) == len(circuit)
                    repeated += gap == 0
                    events += 1
    print("disjoint-hull choices",events,"zero target turns",repeated)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    overlap()
    sections()
    disjoint()
