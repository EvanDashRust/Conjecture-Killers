"""Sums of sibling switches and their literal lifts in a physical ladder."""
from collections import Counter
from itertools import combinations
import networkx as nx

counts = Counter()


def ladder(m, height):
    # One actual ray and its unused siblings. The two approaches start at
    # a common ancestor site. The two marked ends have one edge to a new
    # site for the final shifted-power check.
    f = nx.Graph()
    rail = [[(s, x) for x in range(height+1)] for s in range(2)]
    for a in rail:
        nx.add_path(f, a)
    tail = height+2
    nx.add_path(f, [rail[0][height], "T0", "w", "star", "v"]+
                [("initial", i) for i in range(tail-1)]+[rail[0][0]])
    transits = []
    for i in range(height):
        leg = [rail[0][i]]+[("leg", i, j) for j in range(m-2*i-1)]+[rail[1][i]]
        nx.add_path(f, leg)
        transits.append(leg)
    assert min(map(len, transits)) >= 2

    def check(indices):
        assert len(indices) % 2 == 0
        side = 0
        path = ["v"]+[("initial", j) for j in range(tail-1)]+[rail[0][0]]
        for i in range(height):
            if i in indices:
                path.extend(transits[i][::1-2*side][1:])
                side = 1-side
            path.append(rail[side][i+1])
        assert side == 0
        path.extend(["T0", "w", "star"])
        assert nx.is_simple_path(f, path) and f.has_edge(path[-1], path[0])
        actual = len(path)
        assert actual == 2*height+6+sum(m-2*i for i in indices)
        counts["physical"] += 1
        return actual
    return check


def indices(h, t, total):
    # Independent realization of a given sum of t distinct zero-based indices.
    values = list(range(t))
    excess = total-sum(values)
    for j in range(t-1, -1, -1):
        add = min(excess, h-t)
        values[j] += add
        excess -= add
    assert excess == 0 and len(set(values)) == t and sum(values) == total
    return values


def interval(h, t, m, base):
    return base+t*m-t*(2*h-t-1), base+t*m-t*(t-1)


for h in range(2, 12):
    m = 3*h+10
    physical = ladder(m, h)
    for t in range(0, h+1, 2):
        low, high = interval(h, t, m, 2*h+6)
        seen = {physical(i) for i in combinations(range(h), t)}
        assert seen == set(range(low, high+1, 2))
        counts["intervals"] += 1

h, m = 180, 500
physical = ladder(m, h)
for t in range(2, h+1, 2):
    low, high = interval(h, t, m, 2*h+6)
    for j in range(low.bit_length()-1, high.bit_length()):
        power = 1 << j
        if low <= power <= high:
            pick = indices(h, t, (2*h+6+t*m-power)//2)
            assert physical(pick) == power
            counts["dyadic_lifts"] += 1
# Check disjoint ranges of the numerical inequality without floating-point
# powers. H = 100 sqrt(m) and the ratio assumptions used in SwitchDepth.
for e in range(17, 64):
    w = 10**e
    m = w*w
    h = 10**12*w
    size = 100*w
    assert m > 1000*h
    for M in (m, m-6*h):
        for b in (4, 2*m+2):
            t0 = 2*((size+15)//16)
            t1 = 2*(size//4)
            low = interval(size, t0, M, b)[0]
            high = interval(size, t1, M, b)[1]
            assert high > 2*low
            assert size**2 // 8 > 2*m
            assert low <= 1 << (low-1).bit_length() <= high
            counts["long_ranges"] += 1
for k in sorted(counts):
    print(k, counts[k])
assert counts["dyadic_lifts"] > 0
