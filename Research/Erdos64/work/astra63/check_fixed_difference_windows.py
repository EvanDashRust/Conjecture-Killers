"""Small exact checks for fixed_difference_windows and the residue rules.

Only finite arithmetic and particular local physical constructions are
tested. Run with assertions enabled. No external modules are needed.
"""
from itertools import combinations, permutations, product
from math import gcd
from random import Random

rng = Random(640101)


def triples():
    cases = negative = tight = 0
    # Nonmonotone landings and *variable* maxima are intentional.
    for p in range(2, 6):
        for x, y in product(combinations(range(10), 3), permutations(range(4), 3)):
            for b in product(range(p, 2*p), repeat=3):
                h = [b[i]+b[j]+abs(y[i]-y[j])-x[j]+x[i]
                     for i, j in ((0,1),(1,2),(0,2))]
                assert h[0]+h[1]-h[2] >= 2*b[1]
                assert 3*max(h[0],h[1],-h[2]) >= 2*p
                tight += 3*max(map(abs,h)) == 2*p
                negative += min(h) < 0
                cases += 1
    assert negative
    # Exact equality of the factor 2/3, including a reverse discrepancy.
    x = [0, 5, 10]
    b = [3, 3, 3]
    y = [0, 1, 2]
    assert [b[i]+b[j]+abs(y[i]-y[j])-x[j]+x[i]
            for i, j in ((0,1),(1,2),(0,2))] == [2,2,-2]
    print("variable triples", cases, "some negative", negative, "tight", tight,
          "plus explicit equality")


def route(a, b, key, base, vals):
    # Detour with distinct red ends through a private blue segment.
    i, j = vals
    m = (key*3) % 5
    n = m + (key % 4) + 1
    z = [('blue',key,t) for t in range(m,n+1)]
    if key % 2:
        z.reverse()
    return ([a]+[('out',key,t) for t in range(base+i-1)]
            + z + [('back',key,t) for t in range(base+j-1)]+[b])


def physical():
    reversals = nested = 0
    for f in range(1, 10):
        for base in (2, 4, 15):
            for n in range(2, 7):
                left = [1+3*i for i in range(n)]
                for order in permutations(range(n)):
                    right = [3*n+1+4*i for i in order]
                    choices = [tuple(rng.choice((0,f)) for _ in range(2))
                               for _ in range(n)]
                    detours = [route(left[i],right[i],i,base,choices[i])
                               for i in range(n)]
                    best = 0
                    signature = None
                    for i in range(n):
                        if right[i] <= right[best]:
                            best = i
                            continue
                        j = best
                        walk = (list(range(left[j]))+detours[j]
                                +list(range(right[j]-1,left[i],-1))
                                +detours[i]+list(range(right[i]+1,10*n)))
                        assert len(set(walk)) == len(walk)
                        R = 10*n-len(walk)
                        cur = sum(right[k]-left[k]-len(detours[k])+1
                                  for k in (i,j))-R
                        assert cur == 2*(right[j]-left[i])
                        assert signature is None or cur < signature
                        signature = cur
                        reversals += 1
                # Independent detours when both outside arms are on the left.
                right = [8*n-4*i for i in range(n)]
                for options in product(range(3),repeat=n//2):
                    walk, cost = [0], 3*n
                    for i, op in enumerate(options):
                        if not op:
                            continue
                        j = 2*i
                        walk += list(range(walk[-1]+1,left[j]))
                        r1 = route(left[j],right[j],j,base,((op-1)*f,0))
                        r2 = route(left[j+1],right[j+1],j+1,base,(0,0))
                        walk += r1+list(range(right[j]-1,right[j+1],-1))+r2[::-1]
                        cost += len(r1)+len(r2)-2+right[j]-right[j+1]-left[j+1]+left[j]
                    walk += list(range(walk[-1]+1,3*n+1))
                    assert len(walk)-1 == cost and len(set(walk)) == len(walk)
                    nested += 1
    print("two-stage detour signatures",reversals,"nested lifts",nested)


def span_controls():
    pairs = small = wide = either = 0
    # Check exact totals by testing the *sets*, without interval inference.
    for _ in range(12000):
        D = 1024
        f = rng.randrange(1,12)
        w = rng.randrange(64, 600)
        u = rng.randrange(0, min(16,w//64)+1)
        v = rng.randrange(0, w//64+1)
        step = rng.randrange(1,f+1)
        p, r = [rng.randrange(D//2, 2*D-f+1) for _ in range(2)]
        if rng.getrandbits(1):
            p = 2*D-rng.randrange(f,80)
            r = 2*D-rng.randrange(f,80)
        t = range(u,u+w+step,step)
        s = rng.randrange(max(0,u-w//64),17)
        H = 1 << ((2*D-p).bit_length()-1)
        a, b = [], []
        for first,run,F in ((0,p,a),(v,r,b)):
            while first < run:
                F.append(first)
                first += rng.randrange(1,w+1)
            F.extend(range(run,run+f))
            while F[-1] < D:
                F.append(F[-1]+rng.randrange(1,w+1))
            assert F[-1] < 2*D
        def hit(x, y):
            # Binary masks of attainable x + connector totals
            mask = sum(1<<z for z in t)
            reach = 0
            for z in x:
                reach |= mask << z
            return any(g >= z and (reach >> (g-z)) & 1
                       for g in (D, 2*D, 4*D) for z in y)
        assert 2*u+a[0]+b[0] <= t[-1]
        found = hit(range(p,p+f),b)
        assert found or hit(range(r,r+f),a)
        either += 1
        if 2*D-b[-1] < 2*H and (4*s <= H or 16*H <= s):
            assert found
            pairs += 1
            small += s < u
            wide += H*8 <= w
    assert small and wide
    print("two unlocated runs",either,"span conditions",pairs,
          "minimum above straight",small,"small H",wide)


def gains():
    checked = 0
    for f in range(1, 14):
        for size in range(1, 26):
            vals = [{0, 7*i+9, 7*i+9+f} for i in range(size)]
            # Explicit signed normalization for one gcd class.
            g = gcd(*vals[0])
            vals = [S for S in vals if gcd(*S)==g]
            signs = [rng.choice((-1,1)) for S in vals]
            added = {0}
            for S,sgn in zip(vals,signs):
                added = {x+sgn*y for x in added for y in S}
            assert 0 in added and f%g == 0 and gcd(*added) == g
            checked += 1
    print("signed gcd and zero", checked)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    triples()
    physical()
    span_controls()
    gains()
