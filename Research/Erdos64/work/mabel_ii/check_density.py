"""Finite stress tests of the residue, reflection, and reserve calculations.
Exact integer tests except for the explicitly labelled Fourier controls.
"""
from itertools import combinations, product
from math import pi, cos, sin
import random

from check_windows import bits, seg, transform


def coset_counts():
    # q open cosets, r and s occupied. The first two functions need not
    # have equal means. Check the uniform slack implication exactly.
    count = 0
    for q in range(2, 33):
        for r in range(1, q+1):
            for s in range(1, q+2-r):
                for a in range(1, 4*r+1):
                    for b in range(1, 4*s+1):
                        # a/4, b/4 in coset units.
                        gap = a+b-4*(r+s-1)
                        if gap > 0:
                            assert (a*s+b*r)*q >= (4*q+gap)*r*s
                            count += 1
    print("finite-quotient coset inequalities tested", count)

    # Check the actual Kneser obstruction for all positive supports
    # in small finite groups. Use stabilizer quotient before taking means.
    cases = 0
    for n in range(2, 10):
        full = (1 << n) - 1
        for a, b in combinations(range(1, full+1), 2):
            s = transform(a, b)
            s = (s | (s >> n)) & full
            if s.bit_count() >= a.bit_count()+b.bit_count() or s == full:
                continue
            shifts = sum(1 << k for k in range(n)
                         if ((s << k | s >> (n-k)) & full) == s)
            q = n//shifts.bit_count()
            r = len({i % q for i in bits(a)})
            u = len({i % q for i in bits(b)})
            assert s.bit_count()*q == (r+u-1)*n
            assert q*(a.bit_count()*u+b.bit_count()*r) > n*r*u
            cases += 1
    print("proper small cyclic critical pairs (distinct sets)", cases)


def periodic_examples():
    for h in [3, 4, 5, 8]:
        for m in range(2, 16):
            q = h*m
            t = q*q-1
            a = sum(seg(q*j, q*j+m-1) for j in range(q))
            s = 1
            for _ in range(h):
                s = transform(s, a)
            assert not ((s >> t) & 1)
            assert h*a.bit_count() == t+1
            # A single extra consecutive residue per period per set
            # supplies all the missing residues in this model.
            a |= sum(1 << (q*j+m) for j in range(q))
            s = 1
            for _ in range(h):
                s = transform(s, a)
            assert (s >> t) & 1
    print("strict threshold obstruction and widening, 56 periodic systems")


def run_translation():
    # Evaluate the exact double counting on an interval, including ends.
    cases = 0
    for n in range(4, 14):
        for f in range(1 << n):
            for g in range(1, 4):
                l = n//2
                pairs = 0
                paid = set()
                for i in range(n-l+1):
                    if not all((f >> j) & 1 for j in range(i, i+g)):
                        continue
                    for z in range(i, i+l):
                        if not (f >> z) & 1:
                            v = i+(z-i)%g
                            assert 0 <= z-v <= l and (f >> v) & 1
                            pairs += 1
                            paid.add((v,z))
                assert pairs <= g*len(paid)
                assert len(paid) <= sum((f ^ (f << d)).bit_count()
                                        for d in range(g, l+1, g))
                cases += 1
    print("translation/runs double counts", cases)


def slab_sweep(data):
    start = sorted(data)
    i = 0
    charge = 0
    while i < len(start):
        l = start[i]
        r = l+data[l]
        while i < len(start) and l < r:
            assert start[i] >= l
            stop = r
            while i < len(start) and start[i] < r:
                x = start[i]
                stop = max(stop, x+data[x])
                i += 1
            charge += stop-l
            l, r = r, stop
    assert charge <= 2*(max(x+v for x, v in data.items())-min(data))
    return charge


def slabs_and_halos():
    rng = random.Random(4876)
    steps = 0
    for _ in range(4000):
        n = rng.randint(4, 90)
        xs = rng.sample(range(n), rng.randint(1, n))
        a = {x: rng.randint(1, n-x) for x in xs}
        slab_sweep(a)
        # Test one-sided bad intervals at the EXACT largest observed defect
        # ratio in this list. Here p_x = w_x/4 in scaled units.
        num, den = 0, 1
        for x, w in a.items():
            hits = sum(x <= y < x+w and a[y] <= 4*w for y in xs)
            if hits*den > num*w:
                num, den = hits, w
        assert len(a)*den <= 11*n*num
        # The maximum over all intervals can be found by scanning endpoint
        # pairs and including the cap of the most expensive counted site.
        sig, length = 0, 0
        for lo in xs:
            for hi in xs:
                if hi < lo:
                    continue
                h = sorted(a[x] for x in xs if lo <= x <= hi)
                for m, b in enumerate(h,1):
                    size = max(hi-lo+1, b)
                    if m*length > sig*size or length == 0:
                        sig, length = m, size
        union = set()
        for x in xs:
            union.update(range(x, x+a[x]+1))
        assert len(xs)*length <= sig*len(union)
        steps += len(xs)
    print("slab and halo controls: 4000 cases, total positions", steps)


def numerical_fourier():
    # Check Parseval/dyadic energy on all indicator words through length 12
    # by summing square numerators over integers (zero extension).
    tested = 0
    for n in range(2,13):
        for f in range(1, 1 << n):
            bmax = 16
            lhs = 0
            for b in (1, 2, 4, 8, 16):
                for i in range(-b, n+b):
                    right = ((f >> max(0,i+1)) & ((1 << max(0, i+b+1-max(0,i+1)))-1)).bit_count()
                    left = ((f >> max(0, i-b)) & ((1 << max(0,i-max(0,i-b)))-1)).bit_count()
                    lhs += (right-left)**2*(bmax//b)**2
            assert lhs <= 64*bmax*bmax*f.bit_count()
            tested += 1
    print("dyadic square energies (integer numerators)", tested)
    peak = 0
    for j in range(1, 10001):
        theta = j*pi/10000
        sq = 0
        for b in [1 << i for i in range(17)]:
            val = 2*sin(b*theta/2)*sin((b+1)*theta/2)/(b*sin(theta/2))
            assert abs(val) <= min(2*b*theta, 2/(b*sin(theta/2)))+1e-8
            sq += val*val
        peak = max(peak,sq)
    assert abs(cos(pi*.28)) < cos(pi/4)
    print("floating multiplier grid peak (diagnostic only)", round(peak, 6))


def joint_routes():
    # Direct DFS in a skeleton with privately threaded arms whose labels may
    # repeat. Compare *all* target supports of a disjoint label assignment.
    import networkx as nx
    rng = random.Random(20270101)
    modeled = 0
    conflicted = 0
    for _ in range(360):
        n = 10
        g = nx.path_graph(n)
        costs = {}
        tips = {}
        for x in range(n):
            y = n+rng.randrange(3)
            opts = sorted(set([rng.randint(1,6),rng.randint(3,10)]))
            costs[x] = opts
            g.add_edge(x,y)
            tips[x] = y
        actual = set()
        for route in nx.all_simple_paths(g, 0, n-1):
            length = 1
            for i,j in zip(route,route[1:]):
                if max(i,j) < n:
                    length <<= 1
                else:
                    length = transform(length, sum(1 << c for c in costs[min(i,j)]))
            actual.update(bits(length))
        bank = [(i,j,tips[i]) for i,j in combinations(range(n),2) if tips[i]==tips[j]]
        for a,b in combinations(bank,2):
            i,j,y = a
            u,v,z = b
            if j >= u:
                continue
            totals = {n-1-(j-i)-(v-u)+sum(opts)
                      for opts in product(costs[i],costs[j],costs[u],costs[v])}
            if z != y:
                assert totals <= actual
                modeled += 1
            elif not totals <= actual:
                conflicted += 1
    assert conflicted > 0
    print("valid joint detours", modeled, "false totals on repeated-label controls", conflicted)


if __name__ == "__main__":
    assert __debug__
    coset_counts()
    periodic_examples()
    run_translation()
    slabs_and_halos()
    numerical_fourier()
    joint_routes()
