"""Controls for gap_free_ladders.md and growing_labels_no_ratio.md.

No physical realizability or global density claim is inferred from these tests.
"""
from fractions import Fraction as F
from itertools import product
from random import Random


def hits(lo, hi):
    assert lo >= 4
    return (1 << (lo - 1).bit_length()) <= hi


def arithmetic():
    tests = nontrivial = 0
    for D in (1, 2, 3, 16, 71, 103):
        # Include near-miss origins and irregular separations of powers.
        candidates = []
        first = (400 * D).bit_length()
        for i in range(first, first + 6):
            p = 1 << i
            candidates.extend((p + 1, p + 3 * D, p + 10 * D - 1, p + 10 * D))
        for s, middle1, middle2 in product(candidates, repeat=3):
            a, b = middle1 - s, middle2 - s
            if min(a, b) <= 300 * D:
                continue
            lows = [s, middle1, middle2, s + a + b]
            ok = [hits(x, 2 * x - 20 * D) for x in lows]
            assert any(ok)
            tests += 1
            nontrivial += not any(ok[:3])
    assert nontrivial
    print("Four lower sums", tests, "first three intervals miss", nontrivial)


def weaves():
    rng = Random(64046)
    checked = 0
    for D in (2048, 4096, 8192, 65536, 2**24):
        for _ in range(700):
            # x_i increasing, y_i decreasing, 0 and 7 are end records.
            X, Y = [0], [0]
            for _ in range(7):
                X.append(X[-1] + rng.randint(1, D // 1024))
                Y.append(Y[-1] - rng.randint(1, D // 1024))
            assert max(X[-1], -Y[-1]) < D // 128
            rung = [rng.randint(201 * D, 4000 * D) for _ in range(8)]
            arms = [rng.randint(1, D**2) for _ in range(2)]
            costs, found = [], False
            for b, c in product(range(2), repeat=2):
                use = [1, 2] + ([3, 4] if b else []) + ([5, 6] if c else [])
                visited = [('x', 0)]
                price = sum(arms)
                last = 0
                for i, j in zip(use[::2], use[1::2]):
                    visited.extend(('x', h) for h in range(last + 1, i + 1))
                    visited.extend(('y', h) for h in range(i, j + 1))
                    visited.append(('x', j))
                    price += X[i]-X[last]+rung[i]+Y[i]-Y[j]+rung[j]
                    last = j
                visited.extend(('x', h) for h in range(last + 1, 8))
                price += X[7] - X[last]
                assert len(set(visited)) == len(visited)
                costs.append(price)
                found |= hits(price, 2*price-20*D)
            assert found
            assert costs[0] + costs[3] == costs[1] + costs[2]
            assert min(costs[1], costs[2]) > costs[0] + 300*D
            checked += 1
    print("Independent rail traces", checked * 4)


def scale():
    a = F(501, 1000)       # D exponent upper threshold
    h = F(1, 2000)
    b = F(998, 1000)       # final bin exponent
    t = F(79, 80)          # maximum first toggle exponent
    gaps = {
        "first weave": 2*a - h - 1,
        "breaks": 1 - a - h,
        "arm payment": 1 - 3*a/2 - h,
        "final projection": 1 - b - h,
        "final span": b - a,
        "grid": b - a*(1+t),
        "reservation": t + F(11, 12) - 1,
        "endpoint": t + 1 - F(3, 2),
    }
    assert min(gaps.values()) > 0
    assert gaps["grid"] == F(181, 80000)
    print("Positive scale margins", [(k, str(v)) for k, v in gaps.items()])


def grouping():
    # Count breaks and the location of the closing label in either rail.
    checks = 0
    for k in range(6, 90):
        for h in range(1, min(10, k//3)+1):
            for cut in range(k+1):
                left = [i % h for i in range(k)]
                densest = max(range(h), key=left.count)
                selected = [i for i, v in enumerate(left) if v == densest]
                # A split on either rail cuts the index list into two runs.
                safe = max(([i for i in selected if i < cut],
                            [i for i in selected if i >= cut]), key=len)
                assert 2*h*len(safe) >= k
                if len(safe) >= 4:
                    used = 2*((len(safe)-2)//2)
                    assert used >= len(safe)-3
                checks += 1
    print("Opening-label split controls", checks)


if __name__ == "__main__":
    arithmetic()
    weaves()
    scale()
    grouping()
    print("Finite arithmetic and support tests, not a cutoff calculation.")
