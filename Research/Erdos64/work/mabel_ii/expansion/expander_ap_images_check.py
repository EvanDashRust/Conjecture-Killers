"""Counts reflected and translated image constraints on finite cyclic sets.

Run python -B expander_ap_images_check.py. This tests the set inequality,
including the orientations. It does not invoke the physical projection.
"""
from fractions import Fraction


def rotated(mask, t, m):
    r = t % m
    return ((mask << r) | (mask >> (m-r))) & ((1 << m)-1)


def exact(m, W, U):
    tests = both = 0
    best = Fraction()
    sets = [[] for _ in range(m+1)]
    for mask in range(1 << m):
        sets[mask.bit_count()].append(mask)
    # Every nonempty system can be translated to contain the first site
    # in L+ when l>0, and in H+ otherwise.
    for l in range(m//2+1):
        for a in sets[l]:
            if l and a % 2 == 0:
                continue
            for b in sets[l]:
                w, ww = (rotated(b, t, m) for t in (W, 2*W))
                if a & (w | ww):
                    continue
                assert (a & b).bit_count() <= m-2*l
                u, uu = (rotated(b, t, m) for t in (U, 2*U))
                for h in range((m-l)//2+1):
                    for x in sets[h]:
                        if x & (a | u | uu):
                            continue
                        if not l and h and x % 2 == 0:
                            continue
                        allowed = ((1 << m)-1) ^ (b |
                            rotated(a | x, -U, m) |
                            rotated(a | x, -2*U, m))
                        if allowed.bit_count() < h:
                            continue
                        # There is at least one H- of the required size.
                        t = m-2*h-l
                        assert (a & ~u).bit_count() <= t
                        assert (uu & ~a).bit_count() <= t
                        assert (u & ~b).bit_count() <= 2*t
                        assert l-3*t <= (a & b).bit_count()
                        assert 3*(h+l) <= 2*m
                        best = max(best, Fraction(h+l, m))
                        tests += 1
                        both += bool(h and l)
    return tests, both, best


if __name__ == '__main__':
    tests = mixed = 0
    opt = Fraction()
    for m in range(3, 11):
        for W, U in ((1,4),(1,8),(2,8)):
            n, both, best = exact(m, W, U)
            tests += n
            mixed += both
            opt = max(opt, best)
    print('finite feasibility classes', tests, 'mixed', mixed)
    print('maximal paired density on tested cyclic sets', opt)
