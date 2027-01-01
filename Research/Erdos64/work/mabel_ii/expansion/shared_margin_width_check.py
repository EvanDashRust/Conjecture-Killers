"""Finite numerical controls for shared_margin_width.md.

No physical saturation theorem or value of the transport constant is inferred.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from random import Random

counts = Counter()
rng = Random(20270101)


def carry_test():
    powers = [1 << k for k in range(0, 11)]
    for limit in range(1, 7):
        for exponent in range(limit+1, 10):
            T = 1 << exponent
            width = T >> limit
            for j in range(1, limit+1):
                for terms in combinations_with_replacement(powers, j):
                    S = sum(terms)
                    M = ((S+T//2)//T)*T
                    if M == 0 or abs(S-M) >= width:
                        continue
                    assert S >= M
                    assert sum(x for x in terms if x >= width) == M
                    assert sum(x for x in terms if x < width) == S-M
                    counts["exact_carries"] += 1
            # At equality the strict window is necessary.
            terms = [T >> i for i in range(1, limit+1)]
            assert sum(terms) == T-width and min(terms) == width
            counts["tight_boundaries"] += 1


def phase_test():
    for x, y in product((1, 2), repeat=2):
        for offsets in [(1,), (2, 3)]:
            assert any(i+j in offsets for i, j in product((-1,0,x), (-1,0,y)))
            counts["shifted_pairs"] += 1
    for m, q in product(range(6, 8193), range(3, 37)):
        M = 2*m+q-2
        D = 1 << m.bit_length()
        if m <= D//2 + 1:
            p = D//2
        elif M+2 >= 2*D:
            p = D
        else:
            # All possible prices in the used shifted tests lie strictly
            # between D/2 and 2D. The preceding shift checks then apply.
            assert m-1 > D//2 and M+2 < 2*D
            counts["single_power_ranges"] += 1
            continue
        assert abs(p-m) <= q+1 and 2*p-M <= 2 and 2*p-(M-2) <= 4
        counts["phase_bounds"] += 1


def denominators(cap, low=1):
    # Enumerate all positive q_i-2 in nondecreasing order under
    # the budget sum(q_i-1) <= cap.
    for x in range(low, cap):
        yield (x,)
        for rest in denominators(cap-x-1, x):
            yield (x,)+rest


def descent_test():
    for q in range(3, 37):
        for den in denominators(q+1):
            weight = sum(den)+len(den)
            assert weight <= q+1 and max(den)+2 <= q+2
            if len(den) >= 2:
                if len(den) == 2 and weight == q+1:
                    assert max(den)+2 <= q
                    for e in (1, 2, 3):
                        assert (e+5) > 2*e
                    counts["saturation_rows"] += 1
                else:
                    assert sum(den) <= q-2 and max(den)+2 < q
                    counts["multiple_stage_rows"] += 1
            if weight <= q-1:
                assert sum(den) <= q-2
            if q == 3 and sum(den) > 2:
                assert den == (3,) and 2*q-weight == 2
            else:
                assert sum(den) <= 2*(q-2)
                if q >= 5:
                    assert F(2*(q-2), sum(den)) >= F(6, 5)
            counts["one_stage_rows"] += 1
    for q in range(3, 70):
        for B in range(0, 25):
            for e in range(-B, 1):
                for j in range(1, q+2):
                    # If every child failed to improve, sum e_i <= j*e.
                    assert j*e < e+2
                    counts["negative_increments"] += 1


def P(a, q):
    return 10**8*(100*(a+1)**2*(q+2))**8


def partial_recursion():
    for _ in range(130):
        a = rng.randint(2, 10**8)
        q0 = rng.randint(3, 80)
        B0 = rng.randint(1, 80)
        b0 = q0+2*(2*B0+q0+1)
        Q = b0+6
        while True:
            k = (Q-b0-5)//2
            if all(6**k*(j-2) > 5**k*b0*2*P(a,j) for j in (Q,Q+1)):
                break
            Q *= 2
        assert Q >= b0 + 6
        # Monotonicity at hazard ranges and the negative-excess prelude.
        for j in (3, 4, 5, q0, b0, Q, Q+1):
            assert P(a,j)*(j-1) < P(a,j+1)*(j-2)
        assert (6**k)*(Q-1) > 5**k*b0*2*P(a,Q+1)
        counts["hazard_thresholds"] += 1

    # Test the accuracy recurrence itself at reduced numerical sizes.
    # Evaluating the actual iterated exponential is intentionally avoided.
    for _ in range(1000):
        D = rng.randint(1, 120)
        M = rng.randint(1, 100)
        delta = rng.randint(1, 10**50)
        B = rng.randint(1, 10**30)
        final = (B+2*delta)*(1<<D)-2*delta
        lower = 64*(final+delta+1)*(1 << (D*M))
        T = 1 << (lower-1).bit_length()
        for j in range(D):
            T >>= rng.randint(1, M)
            assert T >= 64*(B+delta+1)
            B = 2*(B+delta)
            counts["accuracy_steps"] += 1
        assert B == final


if __name__ == "__main__":
    assert __debug__
    carry_test()
    phase_test()
    descent_test()
    partial_recursion()
    for key in sorted(counts):
        print(key, counts[key])
    print("PASS. Numerical implications only. The transport constant remains an input.")
