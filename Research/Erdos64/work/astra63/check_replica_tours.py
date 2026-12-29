"""Checks for the replica tour argument, in the standard library."""
from random import Random
from itertools import permutations, combinations
from math import gcd

rng = Random(6417)


def matrix(n):
    # Tree has one twig per tested label. Costs can be much larger than n.
    d = [[0]*n for _ in range(n)]
    for i in range(1,n):
        prev = rng.randrange(i)
        edge = rng.choice((1,1,3,5,2**rng.randrange(1,15)))
        for j in range(i):
            d[i][j] = d[j][i] = edge+d[prev][j]
    pick = [rng.randrange(n) for _ in range(n)]
    arms = [rng.randrange(1,20) for _ in range(n)]
    return [[0 if x==y else arms[x]+arms[y]+d[pick[x]][pick[y]]
             for y in range(n)] for x in range(n)]


def price(d, order):
    return sum(d[x][y] for x,y in zip(order, order[1:]))


def test_moves():
    cases = trans = orders = 0
    for n in range(4,10):
        for _ in range(20):
            d = matrix(n)
            initial = list(range(n))
            start = [0,n-1]
            gap = max(d[i-1][i] for i in range(1,n))
            for i in range(1,n-1):
                after = start[:-1]+[i,n-1]
                delta = price(d,after)-price(d,start)
                assert 0 <= delta <= 2*gap and delta%2 == 0
                start = after
            assert initial == start
            # Reach all permutations by transposing successive ORIGINAL labels.
            todo = [tuple(start)]
            seen = set(todo)
            cost = 0
            while todo:
                w = todo.pop()
                v = price(d,w)
                cost += v
                assert (v+d[0][-1]) % 2 == 0
                assert v >= d[0][-1]
                for i in range(1,n-2):
                    t = list(w)
                    x,y = w.index(i),w.index(i+1)
                    t[x], t[y] = t[y],t[x]
                    if tuple(t) not in seen:
                        assert abs(price(d,t)-v) <= 4*gap
                        trans += 1
                        seen.add(tuple(t))
                        todo.append(tuple(t))
            assert len(seen) == sum(1 for _ in permutations(range(1,n-1)))
            # Average gain over the direct endpoint distance.
            q = n-2
            pair_sum = sum(d[x][y] for x,y in permutations(range(1,n-1),2))
            assert (cost-len(seen)*d[0][-1])*q >= pair_sum*len(seen)
            cases += 1
            orders += len(seen)
    print("trees, distinct orders, witnessed transpositions", cases, orders, trans)


def test_reserves():
    trials = 0
    for H in range(2,18):
        for _ in range(50):
            menus = []
            for _ in range(4*H*H):
                w = rng.randrange(1,H+1)
                s = {0,w,rng.randrange(w)}
                if gcd(*s)!=1:
                    s.add(rng.choice([1,w-1]))
                assert gcd(*s)==1
                menus.append(s)
            raw = 1
            for s in menus:
                shifted = 0
                for a in s:
                    shifted |= raw << a
                raw = shifted
            W = raw.bit_length()-1
            assert W>=2*H*H
            assert ((raw >> (H*H)) & ((1 << (W-2*H*H+1))-1)).bit_count() == W-2*H*H+1
            trials += 1
    print("full menu reserves", trials)


def test_tours():
    tested = hits = 0
    for _ in range(2500):
        n = rng.randrange(6,40)
        d = matrix(n)
        inc = {0}
        baseline = []
        for i in range(0,n,6):
            v = list(range(i,min(i+6,n)))
            if len(v) < 3:
                baseline.extend(v)
                continue
            span = max(d[x][x+1] for x in v[:-1])
            groups = set()
            for used in range(len(v)-1):
                for ins in permutations(v[1:used+1]):
                    path = [v[0], *ins, v[-1]]
                    groups.add(price(d,path)-d[v[0]][v[-1]])
            assert min(groups)==0 and not any(n%2 for n in groups)
            s = sorted(groups)
            assert all(y-x <= 4*span for x,y in zip(s,s[1:]))
            baseline.extend((v[0], v[-1]))
            inc = {x+y for x in inc for y in (0,max(groups))}
        base = price(d,baseline+[baseline[0]])
        assert base%2==0
        hits += any(x <= 1 << (x-1).bit_length() <= x+2*len(baseline) for x in (base+a for a in inc))
        tested += 1
    print("multi-run choices, direct dyadic hits", tested, hits)
    assert hits > 0


if __name__ == "__main__":
    test_reserves()
    test_moves()
    test_tours()
