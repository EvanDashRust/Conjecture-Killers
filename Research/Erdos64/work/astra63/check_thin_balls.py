"""Finite checks on the chain weights of thin_balls, Python 3."""
from math import sqrt, log
from fractions import Fraction
from random import Random
from collections import Counter

rng = Random(701)
counts = Counter()


def trial(k):
    buckets = Counter()
    charges = Counter()
    total = 0
    for _ in range(k):
        # Internal vertices of this suppressed tree always have >=2 children.
        # Edges carrying a chain need not be all tree edges.
        children = [[]]
        leaves = [0]
        for _ in range(rng.randrange(1, 60)):
            pos = rng.randrange(len(leaves))
            x = leaves.pop(pos)
            for j in range(rng.randint(2, 6)):
                children[x].append(len(children))
                leaves.append(len(children))
                children.append([])
        costs = [rng.randrange(1, 101) if rng.random() < .8 else 0 for _ in children]
        running = [(0, Fraction(1), 0, -1)]
        expected = Fraction(0)
        endsum = Fraction(0)
        endmass = Fraction(0)
        while running:
            x,w,prior,previous = running.pop()
            if costs[x]:
                a = w.denominator.bit_length()-1
                assert w.numerator==1 and 2**a*w<=1<2**(a+1)*w and a>previous
                previous = a
                buckets[a] += 1
                charges[a] += w
                total += 1
                expected += w*costs[x]
                prior += costs[x]
            if not children[x]:
                endsum += prior*w
                endmass += w
            else:
                for j in children[x]:
                    running.append((j,w/len(children[x]),prior,previous))
        assert expected == endsum and endmass == 1
        counts['weighted trees'] += 1
        counts['leaves'] += len(leaves)
    n = max(total,k)*rng.randint(1,30)
    test = 0.
    for a,h in buckets.items():
        assert h<=(2**(a+1))*k
        assert charges[a] <= k
        test += 2**(-a)*(1+sqrt(n*h*log(2+n/h)))
        counts['nonempty weight classes'] += 1
    assert test <= 8*sqrt(n*k*log(2+n/k))
    counts['batches'] += 1


for _ in range(145):
    trial(rng.randint(1,16))
for key in sorted(counts):
    print(key,counts[key])
