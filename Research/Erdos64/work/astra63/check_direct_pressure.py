"""Independent finite checks of the pressure accounting.

These exercise inequalities on actual graphs and weighted trees. They do not
search for a counterexample or verify the combinatorial or asymptotic inputs.
"""

from itertools import combinations
from random import Random
from fractions import Fraction as F

rng = Random(20261231)


def bits(mask):
    while mask:
        t = mask & -mask
        yield t.bit_length() - 1
        mask ^= t


def bit(i):
    return 1 << i


def minimum_scores():
    lower = upper = additive = guards = 0
    # Two potential centers 0,1 and a four-site graph on the remaining sites.
    n = 6
    full = (1 << n) - 1
    Y = 3
    edges = [(a, b) for a, b in combinations(range(n), 2) if not (a < 2 and b < 2)]
    for _ in range(2500):
        adj = [0]*n
        for a, b in edges:
            if rng.getrandbits(1):
                adj[a] |= bit(b)
                adj[b] |= bit(a)
        M, B = rng.randrange(1, 8), rng.randrange(1, 8)
        old = sum(bit(a) for a in range(n) if adj[a].bit_count() < 3)

        def P(mask):
            return sum(((adj[a] & mask).bit_count() - M if bit(a) & Y else 0)
                       - B * ((adj[a] & mask).bit_count() < 3)
                       for a in bits(mask))

        def p(mask):
            return (sum((adj[a] if bit(a) & mask else adj[a] & mask).bit_count()
                        for a in bits(Y)) -
                    M*(Y & mask).bit_count() - B*(old & mask).bit_count())

        for W in range(1, full):
            ext = 0
            for a in bits(W):
                ext |= adj[a] & ~W
            h = ext.bit_count()
            assert P(full) - P(full ^ W) <= p(W) + B*h
            lower += 1
            assert P(W | ext) >= p(W) - (M+B)*h
            upper += 1
            remainder = full ^ (W | ext)
            if remainder:
                assert p(W | remainder) == p(W)+p(remainder)
                additive += 1
            chosen = 0
            for a in bits(ext):
                if adj[a].bit_count() >= 3:
                    blocked = rng.sample(list(bits(adj[a])), 3)
                    if not any(bit(j) & W for j in blocked):
                        chosen |= bit(a)
            assert P(full)-P(full ^ W) <= p(W) + B*(ext ^ chosen).bit_count()
            guards += bool(chosen)
    print("minimum lower / upper / additive / protected:",lower,upper,additive,guards)


def batching():
    count = 0
    for M in (400,401,1000,50000):
        for _ in range(5000):
            ns = [rng.randrange(1, M//3+1) for _ in range(rng.randrange(1,90))]
            # Also exercise terms larger than a full batch.
            if rng.getrandbits(1):
                ns[0] = 5*M
            rng.shuffle(ns)
            total,amount,number,bill=0,0,0,0
            for x in ns:
                amount += x
                number += 1
                if 2*amount >= M:
                    assert number <= M+1
                    assert 100*amount <= 2*(100*amount - M)
                    total += amount
                    bill += 2*(100*amount - M)
                    amount, number = 0,0
            assert max(0,sum(ns)-M) <= total and 100*max(0,sum(ns)-M) <= bill
            count += 1
    print("stack-center batches:",count)


def forest():
    count = partial = 0
    for _ in range(5000):
        n=rng.randrange(2,300)
        parent=[None]+[rng.randrange(i) for i in range(1,n)]
        children=[[] for i in range(n)]
        ancestors=[set() for i in range(n)]
        for x in range(1,n):
            p=parent[x]
            children[p].append(x)
            ancestors[x]=ancestors[p]|{p}
        # Non-tree edges are allowed between comparable nodes.
        adj=[set() for i in range(n)]
        for x in range(1,n):
            for y in ancestors[x]:
                if y==parent[x] or rng.randrange(4)==0:
                    adj[x].add(y)
                    adj[y].add(x)
        special=set()
        for j in range(n):
            if not rng.randrange(16):
                special.update(ancestors[j]|{j})
        cover=set()
        bags={k:[] for k in special|{None}}
        for x in range(n):
            if x in special:continue
            y=parent[x]
            while y is not None and y not in special:
                y=parent[y]
            bags[y].append(x)
        for x,bag in bags.items():
            current=set(bag)
            assert not cover & current
            cover.update(current)
            ext=set().union(*(adj[y] for y in current))-current
            assert ext <= (ancestors[x]|{x} if x is not None else set())
            count += 1
            if len(bag)>=12:
                # A first DFS subtree with at least 5 sites, scanning upwards,
                # can be split by taking whole child subtrees at its top.
                for y in reversed(bag):
                    S={j for j in bag if y in ancestors[j]}|{y}
                    if len(S)>=5:break
                else:
                    assert x is not None
                    y = x
                    S = current | {x}
                assert len(S)>=5
                if len(S)>12:
                    S=set()
                    for child in children[y]:
                        if child not in current:continue
                        S.update(j for j in bag if child in ancestors[j] or j==child)
                        if len(S)>=5:break
                assert 5<=len(S)<=12
                assert set().union(*(adj[j] for j in S))-S <= ancestors[y]|{y}
                partial+=1
        assert cover|special == set(range(n))
    print("DFS bags and partial selections:",count,partial)


def rates():
    for A in (3000,10000,100000):
        assert F(1,1000)-F(1,10000)>F(1,A)
        assert F(84,1000)+F(1,A)<1-F(1,1000)
        assert F(83,1)*F(5,A)<F(1,4)
    # Logarithmic size split uses s>R^80 and s<=4R^4 ell^5.
    assert F(5,80-4)<F(7,100)
    assert F(1,2)-F(1,10)>2*F(7,100)
    assert 83*(4*F(7,100)+5)<500
    for i in range(1,80):
        assert F(1,2*i)<F(1,i)
    print("growth and logarithmic scale powers: passed")


if __name__ == "__main__":
    minimum_scores()
    batching()
    forest()
    rates()
