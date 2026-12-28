"""Finite controls of turn interpolation and the whole-circuit proof.

Standard-library exact arithmetic only. The synthetic coefficients used
for testing interpolation need not be prices on any physical graph.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def bits(mask, n):
    return tuple(i for i in range(n) if mask >> i & 1)


def cycles(edges):
    rows = []
    for mask in range(1, 1 << len(edges)):
        ix = bits(mask, len(edges))
        vertices = Counter(v for i in ix for v in edges[i])
        if set(vertices.values()) != {2}:
            continue
        reached = {next(iter(vertices))}
        for _ in vertices:
            for i in ix:
                if reached.intersection(edges[i]):
                    reached.update(edges[i])
        if len(reached) == len(vertices):
            rows.append(ix)
    return rows


def solver(rows, n):
    # Row operations for 2 p / P. The active columns form an exact
    # rational echelon system, with nonpivot variables set to zero.
    A = [[F(int(i in row)) for i in range(n)] +
         [F(int(j == k)) for k in range(len(rows))] for j, row in enumerate(rows)]
    pivots = []
    for col in range(n):
        r = len(pivots)
        pivot = next((i for i in range(r, len(A)) if A[i][col]), None)
        if pivot is None:
            continue
        pivots.append(col)
        A[r], A[pivot] = A[pivot], A[r]
        A[r] = [x/A[r][col] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col]:
                A[i] = [x-A[i][col]*y for x, y in zip(A[i], A[r])]
    denom = 1
    for row in A:
        for x in row[n:]:
            denom *= x.denominator
    M = [[int(denom*x) for x in row[n:]] for row in A]

    def check(rhs):
        sol = [0]*n
        for v, row in zip(pivots, M):
            numerator = sum(x*y for x, y in zip(row, rhs))
            assert numerator % denom == 0
            sol[v] = numerator//denom
        assert [sum(sol[i] for i in row) for row in rows] == list(rhs)
        return any(x % 2 for x in sol)
    return check


def interpolation():
    P = 11
    tests = [
        (3, [(0,1), (1,2), (2,3), (3,0), (0,2), (1,3)]),
        (3, [(0,1), (1,2), (2,3), (0,1), (1,3), (0,2), (2,3)]),
        (2, [(0,1), (1,2), (0,1), (1,2), (0,2), (0,0)]),
        (1, [(0,1)]*5 + [(1,1)]),
    ]
    out = Counter()
    for k, E in tests:
        # At vertex zero use unit distances on distinct incidences.
        # All other distances and tolls vanish, so h=1.
        C = cycles(E)
        fee = [int(any(0 in E[e] for e in ids)) for ids in C]
        base = [next(j for j, ids in enumerate(C) if [i for i in ids if i >= k] == [v])
                for v in range(k,len(E))]
        solve = solver(C,len(E))
        for values in product(range(P), repeat=k):
            for gaps in product(*(range(fee[j]+1) for j in base)):
                a = list(values)
                out["residue_inputs"] += 1
                for gap, j in zip(gaps, base):
                    a.append((-gap-sum(a[i] for i in C[j] if i < k)) % P)
                sums = [sum(a[i] for i in ids) for ids in C]
                if not all((-s) % P <= u for s, u in zip(sums,fee)):
                    continue
                targets = [2*((s+P-1)//P) for s in sums]
                out["feasible"] += 1
                out["half_price"] += solve(targets)
    assert out['half_price'] and out['feasible'] < out['residue_inputs']
    print("Interpolation", dict(out))


def crossing(rng, word, out):
    n = len(word)
    ell = [rng.randrange(1, 50) for x in word]
    total = sum(ell)
    that = []
    for v in set(word):
        visits = [i for i, t in enumerate(word) if t == v]
        rng.shuffle(visits)
        for j in range(1,len(visits)):
            u = rng.choice(visits[:j])
            w = visits[j]
            for start, stop in ((u,w),(w,u)):
                steps = (stop-start) % n
                nodes = {(start+i) % n for i in range(steps+1)}
                arcs = nodes - {stop}
                width = sum(ell[i] for i in arcs)
                if 2*width <= total:
                    that.append((width,nodes,arcs))
                    break
    touched = set().union(*(row[-1] for row in that))
    missing = set(range(n)) - touched
    out['walks'] += 1
    out['with_repeats'] += bool(that)
    out['exposed_complement'] += bool(that and len(missing) > 1)
    # Direct even-set test after contraction, independent of decomposition.
    if len(missing) >= 2 and that:
        boundary = [(1 << v) ^ (1 << word[(i+1)%n]) for i,v in enumerate(word)]
        carry = 0
        m = sum(1 << i for i in missing)
        for i in range(1,1 << n):
            carry ^= boundary[(i & -i).bit_length()-1]
            if carry == 0:
                support = i ^ (i >> 1)
                assert (m & support) in (0, m)
                out['even_subsets'] += 1
    hit, bill = set(), 0
    for weight, sites, arc in sorted(that, key=lambda e:-e[0]):
        if sites.isdisjoint(hit):
            hit.update(sites)
            bill += weight
    assert 3*bill >= sum(ell[i] for i in touched)


def cover():
    rng = Random(6404)
    out = Counter()
    for _ in range(7000):
        n = rng.randint(2,11)
        alphabet = rng.randint(1,n)
        crossing(rng, [rng.randrange(alphabet) for _ in range(n)], out)
    for t in range(2,1001):
        # Normalize h=1 and use the lower extreme W=100.
        assert 20*(2*t+1) < 99*t
        assert (t-1)*98 > 24*t
    print("Covered turns", dict(out))


def per_circuit_control():
    # One long chord and one nested four-edge chord.
    for j in range(6,22):
        Q = 1 << j
        P = Q**3
        g, f = 8*Q, 4
        a, b = P-(g-1), Q-3
        assert a >= g and b >= f
        assert a+1 >= (Q//8)*g and b+1 >= (Q//8)*f
        for y, lower, upper, claimed in ((g,a,2*a+1,P),
                                           (f,b,2*b+1,Q),
                                           (g-f,a+b,2*(a+b)+2,P)):
            assert claimed < lower+y <= upper+y < 2*claimed
        assert a+b+(g-f) == P+Q-6
    print("Relative-width countercontrols", 16)


if __name__ == "__main__":
    assert __debug__
    interpolation()
    cover()
    per_circuit_control()
