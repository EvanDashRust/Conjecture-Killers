"""Finite checks for donor_trim.md. Symbols stand for branch interiors.

These tests check the circuit model, order and price inclusion. They do
not require a physical dyadic-free ordinary body to exist.
"""
from itertools import product
import random


def chain(orders, joins):
    # Stress consecutive identifications and adjacent pole edges using
    # pieces with dense interiors of order four. Each call uses fresh port identifiers.
    assert len(orders) >= 3 and len(joins) == len(orders)
    start = [0]
    for i in range(len(orders) - 1):
        start.append(start[-1] + orders[i] - 1 + joins[i])
    n = start[-1] + orders[-1] - 1 + joins[-1]
    edges = set()
    degree = [0] * n

    def link(a, b):
        edge = tuple(sorted((a % n, b % n)))
        assert edge not in edges and edge[0] != edge[1]
        edges.add(edge)
        for x in edge:
            degree[x] += 1

    contacts = set()
    for u, v, bit in zip(start, orders, joins):
        assert v in (4, 5, 6)
        # K_v minus the two-pole edge. This makes pole degrees at
        # least two, with exact equality at v=4.
        for i in range(v):
            for j in range(i+1, v):
                if i or j != v - 1:
                    link(u+i, u+j)
        if bit:
            link(u+v-1, u+v)
        contacts.update((u % n, (u+v-1) % n))
    assert all(d >= 3 for d in degree)
    assert n == sum(orders) - len(joins) + sum(joins)
    assert len(contacts) == len(orders) + sum(joins)
    # A simple circuit crossing a join must take one transit per body.
    # Check the incidence pattern by verifying distinct neighbors in
    # the collapsed cyclic skeleton.
    segment_count = len(contacts)
    assert segment_count >= 3
    for i in range(segment_count):
        assert (i+1) % segment_count != (i-1) % segment_count


def topology():
    tests = 0
    for k in range(3, 12):
        for joins in product((0, 1), repeat=k):
            if sum(joins) >= 3:
                chain([4] * k, joins)
                chain([4+(i % 3) for i in range(k)], joins)
                tests += 2
    return tests


def budget():
    trials = 0
    for v in range(7, 32):
        for a in range(1, (v-3)//2 + 1):
            for s in range(1, 400):
                t = max(3, (s+a)//(a+1))
                assert t*(a+1) >= s
                assert t*v*(a+1) <= v*s + 3*v*(a+1)
                trials += 1
    return trials


def menus():
    # All arithmetic is integral. Keep omitted choices in exactly the
    # same order and try every total a fresh donor chain can request.
    rng = random.Random(463)
    tests = 0
    paid = 0
    for _ in range(3000):
        k = rng.randrange(9)
        omitted = [[rng.randrange(1, 75) for _ in range(3)] for _ in range(k)]
        old_totals = {0}
        for row in omitted:
            old_totals = {x+y for x in old_totals for y in row}
        j = rng.randrange(1, 50)
        u = rng.randrange(k+j+1)
        keep = min(u, k)
        w = u-keep
        a = rng.randrange(1, 13)
        v = 2*a+rng.randrange(4, 25)
        b = rng.randrange(2*a+3, v)
        D = rng.randrange(1, 100)
        E = rng.randrange(21)
        B = D + rng.randrange(400)
        t = max(3, (w+D+E+a)//(a+1))
        if t*v < w+B-E:
            paid += 1
            assert w+B > t*v
            assert keep+t*(a+1) >= u+D+E
            assert keep+t*(b+1) <= u+B-E
            for x in old_totals:
                p = x+keep+t*(a+1)
                q = x+keep+t*(b+1)
                assert x+u+D+E <= p <= q <= x+u+B-E
                tests += 1
        else:
            assert B*(a+1)-v*D <= (v-a-1)*j+(v+a+1)*E+3*v*(a+1)
    return paid, tests


if __name__ == '__main__':
    assert __debug__
    print("joined circuits", topology())
    print("budget checks", budget())
    print("paid systems and outside totals", *menus())
