"""Finite arithmetic controls for absolute_prices and circumference_exceptions.

Synthetic menus and maximizing trees are not realizations of graph bodies.
"""
from itertools import product
from random import Random


def gap(A):
    a = sorted(A)
    return max((y-x for x, y in zip(a, a[1:])), default=0)


def add_pair(A, B):
    return {x+y for x in A for y in B}


def excess(A):
    first = last = value = 0
    for x in sorted(A):
        if not last or x != last+1:
            first = x
        if not last:
            value = x-2*first
        value = max(value, x-2*first)
        last = x
    return value


def gap_checks():
    menus = tuple({i+1 for i in range(7) if mask >> i & 1}
                  for mask in range(1, 128))
    pairs = unions = 0
    for A, B in product(menus, repeat=2):
        T = max(gap(A), gap(B))
        assert gap(add_pair(A, B)) <= T
        pairs += 1
        assert gap(A | B) <= max(T, min(A), min(B))
        unions += 1
    assert gap({1, 2} | {51, 52}) == 49
    print("Sum and union gaps", pairs, unions)


def check_reserves():
    # For arbitrary finite menus of gaps at most T an interval of width T
    # suffices. Use the frontier lower inequality also on synthetic passes.
    rng = Random(64045)
    total = failed = 0
    for T in range(1, 9):
        for _ in range(225):
            count = rng.randint(2*T, 2*T+5)
            prices, lows = [], []
            F = rng.randrange(1, 401)
            for i in range(count):
                low = rng.randint(2, 10)
                s = set(range(low, 2*low+4))
                for _ in range(rng.randrange(7)):
                    s.add(max(s)+rng.randint(1, T))
                if rng.randrange(2):
                    s.add(low-1)
                assert gap(s) <= T
                lows.append(low)
                prices.append(s)
            D = F + sum(map(min, prices))
            p = F + sum(map(max, prices))
            A, B = range(T), range(T, 2*T)
            predicted = []
            for reserve in (A, B):
                left = F + sum(lows[i] for i in reserve)
                right = F + sum(2*lows[i]+3 for i in reserve)
                for j, X in enumerate(prices):
                    if j not in reserve:
                        assert gap(X) <= right-left+1
                        left += min(X)
                        right += max(X)
                predicted.append((left, right))
            actual = {F}
            for X in sorted(prices, key=len, reverse=True):
                actual = add_pair(actual, X)
            assert p == max(actual) and D == min(actual)
            for left, right in predicted:
                assert all(x in actual for x in range(left, right+1))
                assert excess(actual) >= right-2*left
            if excess(actual) < 3:
                failed += 1
                for reserve in (A, B):
                    assert sum(max(X) for j, X in enumerate(prices)
                               if j not in reserve) <= 2*D+2
                assert p <= 5*D+4
            total += 1
    print("Frontier intervals", total, "raw excess below three", failed)


def check_tree():
    rng = Random(64)
    # Charge unit cost and one minimum per child.
    # Uniform independent expansion at each level, charged at most T.
    trees = stops = 0
    for T in range(2, 15):
        for _ in range(250):
            depth = rng.randint(2, 7)
            levels = [1]
            remaining = 1
            costs = 0
            for i in range(depth):
                if not remaining or remaining >= 2*T:
                    break
                new = 0
                for _ in range(remaining):
                    nf = rng.randrange(1, T+1)
                    children = rng.randint(0, T-nf) if i+1 < depth else 0
                    new += children
                    costs += nf
                remaining = new
                levels.append(remaining)
            if remaining:
                assert remaining >= 2*T
                stops += 1
            assert costs+remaining <= T + 2*T*(depth+1)*T
            assert max(levels[:-1]) < 2*T
            trees += 1
    print("Synthetic levels", trees, "large-frontier stops", stops)


def check_constants():
    rows = 0
    for M in (3, 4, 14, 31, 127, 511, 10**5, 10**9):
        L = M*M
        W = 32 * 10**8 * L**4 * M**9
        assert W < 2**32 * M**17
        for w in (1, 37, W):
            T = L*w
            H = 128*T*T
            D = T + 2*T*(H+1)*T
            assert D <= 259*T**4
            assert 5*D+4 <= 2**11*T**4 <= 2**139*M**76
            for k in (1, 3, 56, 2**1000):
                p = 2**11*T**4
                assert (2*k*p-1).bit_length() <= (
                    141+(k-1).bit_length()+76*(M-1).bit_length())
                rows += 1
    print("Price and projection checks", rows)


if __name__ == "__main__":
    gap_checks()
    check_reserves()
    check_tree()
    check_constants()
    print("Finite controls only. No graph-order search or Lean proof.")
