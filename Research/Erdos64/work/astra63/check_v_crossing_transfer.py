"""Finite arithmetic controls for v_crossing_transfer.md."""

from fractions import Fraction
from itertools import product
from random import Random

rng = Random(641500)


def arm_intervals():
    cases = [(1,1)]
    for b in range(2,42):
        signs = [-3,-2,-1]
        if b >= 3:
            signs.append(0)
        if b >= 4:
            signs.append(1)
        cases.extend((b, 2*b-s) for s in signs)
    for a,b in cases:
        assert 2*a-b <= 1
        assert a == b == 1 or b>a
        assert any((a+1+j) % 2 == 0 for j in range(min(b-a,1)+1))
    tests = 0
    troublesome = 0
    for one,two in product(cases, repeat=2):
        # At t, on a length-3 prefix, the two internal sites are at distances 1,2.
        # On the far side an extra approach to the center contributes an arbitrary d.
        for prefix in (0,1,7,140):
            for x,y in [(1,2),(prefix+2,prefix+1)]:
                real = set(range(x+one[0],x+one[1]+1)) | set(range(y+two[0],y+two[1]+1))
                if one[0] != one[1]:
                    candidate = x+one[0]
                elif two[0] != two[1]:
                    candidate = y+two[0]
                else:
                    candidate = min(x,y)+1
                assert {candidate,candidate+1} <= real
                assert any(j % 3 for j in [candidate,candidate+1])
                tests += 1
            if one[0]+two[0] >= 8:
                # Old "adjacent implies both unit" shortcut can fail for positive signed cost.
                lo, hi = one[0]+two[0]+1, one[1]+two[1]+1
                if 1 << (lo-1).bit_length() > hi:
                    troublesome += 1
    assert troublesome > 0
    return len(cases), tests, troublesome


def residue_choices():
    count = [0,0]
    for _ in range(10000):
        b = rng.randint(1,10**40)
        a = rng.randint(1,10**40)
        a += a%3==0
        b += b%3==0
        if b%3 != a%3:
            b += (a-b)%3
        parity = int(a%3 == 1)
        low = rng.randrange(10**110)
        diff = rng.randrange(10**100)
        diff += (a-b-diff)%6
        assert (low+a-low-diff-b)%6 == 0
        assert (diff+a+b)%6 in {2,4}
        for j in range(4):
            p = 1 << (14+parity+2*j)
            assert (p-diff-a-b)%6 == 0
        count[parity] += 1
    return count


def ledger():
    assert Fraction(26,3)+Fraction(16,9)-18 == Fraction(-68,9)
    assert Fraction(-68,9)+4 < 0
    assert Fraction(20,9) > 1
    for j in (10**i for i in range(14, 50)):
        for b,u in [(400000*j,j**3),(j**4,j**10)]:
            assert b*b < u
            assert b+j+u+4*j < j**100
            assert 54*j+b+12700*j < j**100
            assert u+b+4*j < j**100
        assert 54*j < 100*j
    # Integer control on sufficiently late lambda=v^2 with log2 L=lambda.
    for v in range(10,110):
        x, u, w = v**5, v**12, v**16
        assert x*x < u
        assert 7*x + 4*v*v + u < w


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("V intervals, terminal access checks, surviving nonunit adjacencies", *arm_intervals())
    print("residue choices at even and odd exponents", *residue_choices())
    ledger()
    print("revised exponent controls OK")
