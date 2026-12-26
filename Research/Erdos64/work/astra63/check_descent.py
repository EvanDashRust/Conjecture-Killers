"""Finite checks for large_hanging.md and variable_projection.md.

Stores no host data. The symbolic block trees test the numerical descent
even if no graph realizes their lists of block costs. They do not test
the invoked structure or thresholds on a finite minimum.
"""
from itertools import product
from math import gcd, isqrt
from random import Random
from sys import version_info


class Node:
    def __init__(self, c, children, prices):
        self.c = c
        self.children = children
        self.prices = prices
        assert len(children)+1 == len(prices)
        assert all(c <= 2*p and p <= c*c for p in prices)
        self.m = max([prices[-1]+1]+[v.m+d for v,d in zip(children,prices)])


def walk(root, access):
    assert root.m**3 >= 1000*(1+access)**4
    v = root
    earlier = 0
    hops = skips = 0
    while True:
        l = 1+earlier+access
        t = l+v.c
        assert v.m**3 > l**4
        choice = max(v.children,key=lambda w:w.m,default=None)
        if choice is None or choice.m**3 <= t**4:
            break
        if v.prices[v.children.index(choice)]+choice.m < v.m:
            skips += 1
        assert v.m <= choice.m+v.c**2
        earlier += v.c
        v = choice
        hops += 1
    f = earlier+v.c
    assert max(0,root.m-1-f*f)**3 <= t**4
    # Coarse uniform check for F >= sqrt(M)/4 when M is large.
    assert root.m <= 16*f*f
    assert all(w.m**3 <= t**4 for w in v.children)
    # Bound the price of an opening that uses any one bare section.
    a = max([0]+[w.m for w in v.children]+[1])
    assert v.c**2+2*a <= 3*t*t
    return hops, skips, f


def descents():
    trees = eligible = hops = skips = 0
    simple = [Node(c,[],[p]) for c in (1,3,5,10,23,64)
              for p in {(c+1)//2,c,c*c}]
    for c,w,z in product((1,3,5,7,11,13,31), simple,simple):
        for pre in ((c,c,c), ((c+1)//2,c*c,c), (c*c,(c+1)//2,c*c)):
            v = Node(c, [w,z], list(pre))
            for access in (0,1,4,10,43):
                trees += 1
                if v.m**3 >= 1000*(1+access)**4:
                    eligible += 1
                    h,k,_ = walk(v,access)
                    hops += h
                    skips += k
    print('two-level tests',trees,'eligible',eligible,'moves',hops,
          'moves off a maximizing route',skips)
    rng = Random(6421)
    cnt = steps = alts = longest = 0
    for _ in range(12000):
        c = rng.randrange(2,1<<rng.randrange(4,31))
        r = Node(c,[],[rng.randint(c,c*c)])
        for _ in range(rng.randint(1,36)):
            c = rng.randint(1, max(1, isqrt(r.m)))
            k = rng.randint(1, max(1, isqrt(r.m)))
            alt = Node(k,[],[rng.randint((k+1)//2,k*k)])
            r = Node(c,[r,alt],[rng.randint((c+1)//2,c*c) for _ in range(3)])
        access = rng.randrange(max(1,isqrt(r.m)))
        if r.m**3 >= 1000*(1+access)**4:
            cnt += 1
            h,k,_ = walk(r,access)
            steps += h
            longest = max(h,longest)
            alts += k
    print('deep tests, seed 6421', cnt, 'moves', steps, 'longest descent', longest,
          'moves off a maximizing route',alts)
    assert skips+alts > 0 and longest >= 20


def grid_controls():
    # Exact bitset sums of unequal menus, every ordered word of
    # six from a small family, plus longer independent packets.
    def check(word):
        m = max(map(max,word))
        g = gcd(*word[0])
        assert all(gcd(*a)==g for a in word)
        reachable = 1
        for menu in word:
            nxt = 0
            for y in menu:
                nxt |= reachable << y
            reachable = nxt
        actual = {x for x in range(reachable.bit_length()) if (reachable >> x) & 1}
        assert max(actual) == sum(map(max,word))
        assert all(x%g == 0 for x in actual)
        assert all(y in actual for y in range(24*m*m,len(word)*g-24*m*m+1,2))
        return len(actual)
    sample = [(0,2,5), (0,3,5), (0,2,3,4), (0,1)]
    total = 0
    for word in product(sample, repeat=6):
        total += check(word)
    strata = []
    for e in (1,2):
        long = [tuple(e*x for x in sample[i%4]) for i in range(4000)]
        strata.append(check(long))
    print('mixed price menus',4**6,'sum cardinality total',total,
          'two nonvacuous 4000-arm grids',strata)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    descents()
    grid_controls()
    print('PASS. Numerical controls only.')
