"""Local checks for the fixed-price projection and the bounded patterns.

Run python -B check_bounded_returns.py. These controls are arithmetic and
small physical systems, not hypotheses about large instances.
"""
from itertools import combinations, permutations, product
from math import gcd
from random import Random
from sys import version_info


def choices(vertices):
    return [list(x) for r in range(1, len(vertices)+1)
            for x in combinations(vertices, r)]


def gap(x):
    return max((j-i for i, j in zip(x, x[1:])), default=1)


def grids():
    # The exact_total and unlocated_run inequalities are formalized in Lean.
    # Here cover arbitrary nonuniform connector menus, not just full grids.
    samples = choices(range(7))
    tests = extreme = 0
    for t, b in product(samples, repeat=2):
        for q in range(1, 7):
            if gap(t) > q or gap(b) > t[-1]-t[0]+q:
                continue
            reached = {x+y+z for x in range(q) for y in b for z in t}
            assert reached == set(range(b[0]+t[0], b[-1]+t[-1]+q))
            tests += 1
            if gap(t) == q and gap(b) == t[-1]-t[0]+q:
                extreme += 1
    print('irregular connector fills', tests, 'both step bounds tight', extreme)


def lift(x, y, name, price):
    return [x]+[(name, j) for j in range(1, price)]+[y]


def ladder():
    totals = 0
    for p in range(1, 12):
        for a, b, d in product(range(1, 4), repeat=3):
            # A real theta with one p edge and two flanked alternatives.
            # Three different contacts on each cycle supply the signed costs.
            prices = [p, 2*p+a+b, 2*p+b+d]
            paths = [lift('u', 'v', i, k) for i, k in enumerate(prices)]
            diffs = []
            for i, j in ((0, 1), (0, 2), (1, 2)):
                cycle = paths[i][:-1]+paths[j][:0:-1]
                c = len(cycle)
                assert len(set(cycle)) == c
                ds = (1, (c-1)//2, c-1-(c-1)//2)
                diffs.extend(c-2*l for l in ds)
            signs = diffs[:6]+[-v for v in diffs[6:]]
            assert sum(signs) == 2*p
            # Some component changes may have to go down.
            base = sum(max(0, -u) for u in signs)
            end = sum(max(0, u) for u in signs)
            assert end-base == 2*p
            for residue in range(2*p):
                deficit = 20*2*p+residue
                inc = deficit % (2*p)
                groups = (deficit-inc)//(end-base)
                assert 0 <= inc < 2*p
                assert inc+groups*(end-base) == deficit
                totals += 1
    print('signed theta, all corrections at prices 1 through 11', totals)


def intervals(order):
    pos = sorted(order)
    n = len(pos)
    use = [pos[(n-1)*j//64] for j in range(65)]
    assert min((n-1)*(j+1)//64-(n-1)*j//64
               for j in range(64))*70 >= n
    return use


def selection():
    rng = Random(6420)
    cases = short = long = 0
    for e in (2**j for j in range(3, 17)):
        for n in (2048, 4096, 8192):
            for _ in range(10):
                z = intervals(rng.sample(range(10*n), n))
                if z[-1]-z[0] >= 16*e:
                    s = z[-1]-z[0]
                    assert s//2 >= 4*e
                    long += 1
                else:
                    s = min(b-a for a, b in zip(z, z[1:]))
                    assert 4*s <= e
                    short += 1
                cases += 1
    print('span selection, seed 6420', cases, 'short', short, 'long', long)


def star():
    # Common endpoint contacts require a single physical visit per route.
    tested = unequal = 0
    for p in range(1, 9):
        for a, b, c in combinations(range(16), 3):
            leaves = [lift(x, 'h', x+100, p) for x in (a, b, c)]
            gains = []
            for i, j in ((0, 1), (1, 2), (0, 2)):
                route = leaves[i]+leaves[j][-2::-1]
                assert len(set(route)) == len(route) == 2*p+1
                gains.append(route[-1]-route[0]-2*p)
            assert gains[-1]-gains[0]-gains[1] == 2*p
            assert 2*p % gcd(*gains) == 0
            tested += 1
            unequal += len(set(gains)) > 1
    print('private-spoke triples', tested, 'nonconstant', unequal)


def windows():
    # Every nonneutral shortening of a terminal path uses a nonneutral step.
    # Allow a path to meet old sites in a nonmonotone order.
    tests = 0
    for n in range(2, 8):
        for k in range(n):
            for middle in permutations(range(1, n), k):
                path = [0]+list(middle)+[n]
                spans = [abs(i-j) for i,j in zip(path,path[1:])]
                assert sum(spans) >= n
                assert (sum(spans) == n) == (path == sorted(path))
                tests += 1
    print('ordered and reversed contact traces', tests)


def thresholds():
    # The density inequalities are strict for these input exponents.
    cases = 0
    for j, k in product((1, 4, 12, 118, 301000), repeat=2):
        r = 20*(j+k+20)
        m = 100*(4*r+j+20)
        assert r//2 > j+4 and r > k+j
        assert r//2 > 4
        assert m > 4*r+2*j+30
        assert 115 < 130 and 321+1 < 2000
        cases += 1
    print('power budgets', cases)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    grids()
    ladder()
    selection()
    star()
    windows()
    thresholds()
    print('PASS. Finite controls only.')
