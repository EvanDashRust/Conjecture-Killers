"""Small finite checks for geodesic_excursion_scales and geodesic_tree_bank.

No graph minimality is tested by these numerical controls.
"""
from collections import Counter
from itertools import combinations, product
from random import Random


def avoids(lo, hi):
    assert 3 <= lo <= hi
    return hi < (1 << (lo-1).bit_length())


def recordpairs():
    stat = Counter()
    options = []
    for g in range(1,27):
        for l in range(max(g,2),65):
            for a in (-1,0,1,2):
                if avoids(l+g, 2*l+a+g):
                    P = 1 << ((l+g).bit_length()-1)
                    r = P-l
                    assert g <= 2*r and r < g <= l and 3*(g-r) <= P
                    options.append((g,l,a,P))
    # Positive overlaps admit exactly the two outer path segments.
    for i, (g,l,a,P) in enumerate(options):
        for f,u,b,Q in options[:i+1]:
            # Duplicated spans are allowed as data, not as passing tests.
            for o in range(1,min(g,f)+1):
                y = g+f-2*o
                if not avoids(l+u+y, 2*(l+u)+a+b+y):
                    continue
                D = 1 << ((l+u+y).bit_length()-1)
                stat["overlaps"] += 1
                stat["negative_excess"] += min(a,b) < 0
                if P == Q:
                    assert D == 2*P and y >= P-l+Q-u+1
                else:
                    assert D == max(P,Q)
                    assert (P-l >= u if P > Q else Q-u >= l)
                if y < min(g,f):
                    assert P != Q
                    stat["close"] += 1
    # A pair at a larger price has its span above the smaller lower.
    # Two successive increases must leave any factor-3/2 span band.
    kinds = sorted({(P,g,l) for g,l,a,P in options})
    for P,g,l in kinds:
        for Q,f,u in kinds:
            if Q <= P or f <= l:
                continue
            for R,k,v in kinds:
                if R > Q and k > u:
                    assert 2*k > 3*g
                    stat["ordered_triples"] += 1
    print("Overlap tests", len(options), dict(stat))


def starwords():
    success = 0
    for x,y in product(range(-3,4),repeat=2):
        # Positions 0,x,y at consecutive one-leaf sites.
        if len({0,x,y}) != 3 or abs(y) > 4 or abs(y-x) > 3:
            continue
        if not all(avoids(t,t) for t in (abs(x)+3,abs(y-x)+3,abs(y)+4)):
            continue
        success += 1
        assert 2 in (abs(x), abs(y-x))
    assert success
    print("Bare triple placements",success)
    four = 0
    for points in combinations(range(22),4):
        a,b,c,d=points
        if 4*(b-a)>d-a or 4*(d-c)>d-a:
            continue
        # The two short offsets cannot add to the two longer offsets.
        assert 2*((b-a-1)+(d-c-1)) < (c-a)+(d-b)
        four += 1
    print("End-quarter configurations",four)


def banks():
    rng = Random(64359)
    stat = Counter()
    for _ in range(3500):
        pieces = []
        for i in range(rng.randrange(1,9)):
            if rng.randrange(5) == 0:
                g = l = rng.choice((1,2))
                w = 1
            else:
                g = rng.randrange(2,12)
                l = g + rng.randrange(12)
                w = l + rng.randrange(-1,5)
            assert 2*w >= l and w >= l-1
            pieces.append((g,l,w))
        a = max(range(len(pieces)),key=lambda i:pieces[i][1])
        slack = rng.randrange(13)
        d = slack+sum(g for g,l,w in pieces)
        reachable = 1 << slack
        for i,(g,l,w) in enumerate(pieces):
            options = list(range(l,l+w+1))
            if i != a:
                options.append(g)
            nxt = 0
            for x in options:
                nxt |= reachable << x
            reachable = nxt
        lower = d+pieces[a][1]-pieces[a][0]
        upper = slack + sum(l+w for g,l,w in pieces)
        assert reachable == (1 << (upper+1))-(1 << lower)
        nonres = sum(w for i,(g,l,w) in enumerate(pieces) if i != a)
        assert upper-2*lower >= nonres-d
        head = rng.randint(2,200)
        tail = head + rng.randrange(25)
        if avoids(head+lower,tail+upper):
            assert nonres <= d + 2*head-tail-3
            stat["avoiding"] += 1
        stat['banks'] += 1
    print("Direct path-price sums",dict(stat))


if __name__ == "__main__":
    assert __debug__
    recordpairs()
    starwords()
    banks()
