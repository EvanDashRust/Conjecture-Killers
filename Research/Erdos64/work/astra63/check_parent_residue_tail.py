"""Finite checks for parent_residue_tail.md, no external packages."""
from itertools import combinations, product
from math import gcd, lcm
from random import Random
from collections import deque
from functools import reduce

rng = Random(6429)


def check_cayley():
    count = worst = 0
    for H in range(2, 15):
        for mask in range(1 << (H-1)):
            C = [0, H] + [i for i in range(1, H) if mask & (1 << (i-1))]
            d = reduce(gcd, C)
            b = (H+len(C)-2)//(len(C)-1)
            assert d <= b
            W = 2*lcm(*range(1, b+1))
            diff = {x-y for x in C for y in C}
            # Keep each actual step in a shortest-path tree.
            how = {0: ()}
            todo = deque([0])
            while todo:
                t = todo.popleft()
                for v in diff:
                    j = (t+v) % H
                    if j not in how:
                        how[j] = how[t]+(v,)
                        todo.append(j)
            assert len(how) == H//d
            for f in (1, 2, 3, H):
                v = W*f//2
                terms = how[v % H]
                adjust = (v-sum(terms))//H
                assert len(terms) <= 2*b
                assert sum(terms) + adjust*H == v
                assert 2*(len(terms)+abs(adjust)) <= 16*b*(W+1)
                worst = max(worst, len(terms))
            count += 1
    print("Cayley difference sets and largest shortest distance", count, worst)


def check_smoothing():
    # Physical choices with every available difference a multiple of 6.
    complete = 0
    seen = 0
    for l in (6, 10, 12):
        for _ in range(100):
            N = rng.randrange(12, 50)
            size = l*N
            full = (1 << size)-1
            goal = full//((1 << l)-1)
            S = real = 1
            baseline = 0
            for j in range(300):
                r = l*rng.randrange(7, 14)
                offers = [l*x//2 for x in range(1, r//l-1)]
                V = {}
                for y in offers:
                    gap = r-2*y
                    pos = ((S << gap) & full) & ~S
                    neg = (S >> gap) & ~S
                    V[y] = (pos.bit_count()+neg.bit_count(), pos, neg)
                y = max(offers, key=lambda x: V[x][0])
                gap = r-2*y
                _, pos, neg = V[y]
                baseline += y if pos.bit_count() >= neg.bit_count() else r-y
                S |= pos if pos.bit_count() >= neg.bit_count() else neg
                real = (real << y) | (real << (r-y))
                assert (S << baseline) & ~real == 0
                seen += 1
                if any((S >> i) & goal == goal for i in range(l)):
                    complete += 1
                    break
    assert complete == 300
    print("odd-factor progression constructions and actual turns", complete, seen)


def check_tails():
    count = 0
    for W in (2, 4, 6, 10, 12, 14, 18, 20, 24, 30, 42, 60, 84, 120):
        two_part = W & -W
        u = W//two_part
        period = 1
        while (2**period-1) % u:
            period += 1
        for p in (1, 2, 4, 8, 16, 64, 256):
            for rho in range(W):
                j = next(j for j in range(u) if (rho+j*p-p) % u == 0)
                x = (rho+j*p) % W
                for z in range(1, 13):
                    k = two_part+z*W
                    a = k*(x+p*W*1000) + W*rng.randrange(10000)
                    # independently find the first reachable actual dyadic
                    e = (a-1).bit_length()
                    while ((1 << e)-a) % W and e < a.bit_length()+period+2:
                        e += 1
                    assert a <= 1 << e <= (1 << period)*a
                    assert ((1 << e)-a) % W == 0
                    count += 1
    print("power costs, tail lengths and residue closures", count)

def check_peeling():
    ncase = positive = 0
    # Finite random incidence examples. Thresholds vary by parent.
    for n in range(4, 25):
        for _ in range(40):
            W = rng.choice([2, 4, 6])
            Q = rng.randrange(1, 4)
            deg = [rng.randrange(1, 2*n+3) for _ in range(n)]
            incidences = [(v, rng.randrange(Q), rng.randrange(W))
                          for v in range(n) for _ in range(deg[v])]
            rng.shuffle(incidences)
            E = [(x, y) for x, y in zip(incidences[::2], incidences[1::2])
                 if x[0] != y[0]]
            sector = {(i, j) for i in range(n) for j in range(Q)}
            classes = {s+(w,) for s in sector for w in range(W)}
            def pot():
                return 8*Q*W*len(E)-sum(W*deg[i] for i, j in sector)-sum(deg[i] for i, j, w in classes)
            while True:
                before = pot()
                count = {s: 0 for s in sector.union(classes)}
                for endpoints in E:
                    for x in endpoints:
                        count[x] += 1
                        count[x[:2]] += 1
                bad = [s for s in sector if 8*Q*count[s] < deg[s[0]]]
                bad.extend(c for c in classes if 8*Q*W*count[c] < deg[c[0]])
                if not bad:
                    positive += before > 0
                    assert E or before <= 0
                    break
                v = rng.choice(bad)
                if len(v) == 2:
                    sector.remove(v)
                    classes = {x for x in classes if x[:2] != v}
                else:
                    classes.remove(v)
                E = [(x, y) for x, y in E if x in classes and y in classes]
                assert pot() > before
            ncase += 1
    print("two simultaneous peeling thresholds", ncase, positive)


if __name__ == "__main__":
    check_cayley()
    check_smoothing()
    check_tails()
    check_peeling()
