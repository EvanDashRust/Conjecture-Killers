"""Finite checks for the two-geodesic proof and its gap application.

Integer/rational arithmetic only. Run python -B. Tests do not evaluate
comparison hypotheses or search for a counterexample.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from sys import version_info


def metric_pairs(signs, n):
    # Parent [0,n], D=n/2, subcell width one. Slopes have magnitude 1/4.
    # Evaluate f at half-integers by storing 8*f at position 2*x.
    d = n//2
    y = [0]
    for slope in signs:
        for _ in range(2*n//len(signs)):
            y.append(y[-1]+slope)
    assert len(y) == 2*n+1

    def rho(i, j):
        return 4*(j-i)+abs(y[j]-y[i])

    targets = []
    for a in range(0, n//4, 4):
        x = 2*a+1
        target = 8*(d-4)
        # A root exactly on an integer boundary goes to the right.
        b = max(j for j in range(a, n) if rho(x, 2*j) <= target)
        assert b >= n//4 and b+1 <= n
        assert rho(x, 2*b) <= target < rho(x, 2*b+2)
        targets.append(b)
        # With Lipschitz constant <1 these four corners cover both
        # distance extremes. Include right endpoints in the check.
        for i, j in product((2*a, 2*a+2), (2*b, 2*b+2)):
            assert 8*(d-6) <= rho(i, j) <= 8*(d-2)
    assert len(set(targets)) == n//16
    return len(targets)


def physical():
    # Build two distinct rails. Each second-side start has a private
    # arm to a tree rooted on the first rail. Some arms share their last
    # contact, others share just a root or have reversed contact order.
    # Verify actual substitutions over a long subarc of the first rail
    # as well as an exact closure on the second rail.
    tally = [0]*4
    for roots in product(range(4), repeat=4):
        a = list(range(13))
        b = list(range(13, 26))
        tree = [26, 27, 28, 29]
        edges = {}
        def edge(u, v, p=1):
            key = min(u, v), max(u, v)
            assert u != v and key not in edges and p > 0
            edges[key] = p
        def price(walk):
            assert walk[0] == walk[-1] and len(walk) == len(set(walk))+1
            return sum(edges[min(u,v), max(u,v)] for u,v in zip(walk, walk[1:]))
        for rail in (a, b):
            for u, v in zip(rail, rail[1:]):
                edge(u, v, 12 if rail == b else 1)
        for j, v in enumerate(tree):
            edge(v, a[4*j])
        # Root-to-branch fork at each of four first-side contacts.
        paths = []
        for j, r in enumerate(roots):
            target = 40+j if j % 2 else tree[r]
            if j % 2:
                edge(tree[r], target)
            path = [b[4*j], 30+j, target]
            paths.append(path)
            for u, v in zip(path, path[1:]):
                edge(u, v)
        for i in range(3):
            for j in range(i+1, 4):
                u, v = roots[i], roots[j]
                if u == v:
                    # Last vertices can agree. A longer arm ends at a
                    # leaf, with the actual tree path meeting its parent.
                    first = paths[i]+([tree[u]] if i % 2 else [])
                    last = paths[j]+([tree[v]] if j % 2 else [])
                    mid = []
                    tally[0 if i % 2 == j % 2 == 0 else 1] += 1
                else:
                    first = paths[i]+([tree[u]] if i % 2 else [])
                    last = paths[j]+([tree[v]] if j % 2 else [])
                    step = 1 if v > u else -1
                    mid = [a[k] for k in range(4*u, 4*v+step, step)]
                    tally[2 if step > 0 else 3] += 1
                route = first + mid + list(reversed(last))[int(u == v):] + b[4*i:4*j][::-1]
                got = price(route)
                assert got == 48*(j-i)+4+4*abs(u-v)+2*(u != v)+i%2+j%2
                assert got % 2 == (i+j) % 2
                if (i+j) % 2 == 0:
                    p = 1 << got.bit_length()
                    k = route.index(b[4*i+2])
                    fresh = 80+4*i+j
                    edge(route[k], fresh, 12)
                    edge(fresh, route[k+1], p-got)
                    assert price(route[:k+1]+[fresh]+route[k+1:]) == p
                if u != v:
                    r = route.index(a[4*u])
                    fresh = 100+4*i+j
                    edge(route[r+1], fresh, 1)
                    edge(fresh, route[r+2], 3)
                    assert price(route[:r+2]+[fresh]+route[r+2:]) == got+3
    assert all(tally)
    print('two-side cycles shared / same root / forward / reverse', tally)

def scale_checks():
    for delta in (F(1), F(1,10**9), F(1,10**30)):
        nu = min(F(1, 10**10), delta/10)
        alpha = nu/10**6
        nu2 = alpha/20
        beta = nu2/10**6
        xi = beta/100
        # First-side localization, price discard, second-side locality.
        assert 1-900*alpha < 1-alpha/2
        assert 1-alpha/2 < (1-2*beta)*(1-alpha/4)
        assert (1-2*beta)*(1+alpha/400) > 1
        assert 1-alpha/2 < 1-nu2 < 1-xi-beta
        assert 1-499*beta < (1-xi-beta)*(1-400*beta)
        assert (1-xi-beta)*(1+4*beta) > 1
        assert 2*xi < beta/2
    print('two-level power margins checked exactly')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    for n in (32, 64, 128):
        cnt = sum(metric_pairs(signs, n) for signs in product((-1,0,1), repeat=8))
        print('metric subcells', n, 'all 6561 slope patterns, pairs', cnt)
    rng = Random(6403)
    n = 256
    count = sum(metric_pairs([rng.choice((-1,1)) for i in range(n)],n)
                for _ in range(100))
    print('unit-scale slope switches, seed 6403, pairs', count)
    physical()
    scale_checks()
    print('PASS. Local controls only.')
