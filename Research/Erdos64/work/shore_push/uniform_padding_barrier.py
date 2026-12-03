"""Check the interval arithmetic and order equalization of UniformPaddingBarrier.md."""

from itertools import permutations


def hits_power(intervals):
    for low, high in intervals:
        if 1 << (low - 1).bit_length() <= high:
            return True
    return False


def sums(left, right, shift):
    return [(a + c + shift, b + d + shift) for a, b in left for c, d in right]


def puncture(first, second):
    zero = [(0, 0)]
    return [sums(first, zero, -1), sums(second, zero, -1), sums(first, second, -2)]


def check(k):
    a, c, b = 3 * k // 2, 5 * k // 2, 13 * k - 1
    small = [(a, a), (3 * k, 4 * k)]
    large = [(c, c), (b, b), (15 * k, 16 * k)]
    assert not hits_power(sums(small, large, 2))
    for shift in [0, 1]:
        assert hits_power(sums(small, large, shift))
    for menu in [small, large]:
        low, top = menu[-1]
        assert top - low >= k and top.bit_count() == 1
        assert top + 1 > 2 * (1 + menu[0][0])
        for shift in [0, 1, 2]:
            assert hits_power(sums(menu, menu, shift))
    internal = [(3, 3), (a + 3 * k, a + 4 * k),
                (28 * k - 5, 29 * k - 5), (b + c, b + c),
                (15 * k + c, 16 * k + c)]
    assert not hits_power(internal)
    large_order = c + b + (15 * k - 3) + k
    small_order = a + 4 * k
    assert large_order == 63 * k // 2 - 4
    q, remainder = divmod(large_order - small_order, 494)
    z = remainder // 2
    assert small_order + q * 494 + 2 * z == large_order
    assert 17 * q + 5 * z <= a
    left = puncture(small[:1], small[1:])
    right = puncture(large[:1], large[1:])
    matrix = [[hits_power(sums(p, q, 2)) for q in right] for p in left]
    assert matrix == [[True, False, False], [False, True, False], [False]*3]
    clean = [p for p in permutations(range(3)) if not any(matrix[i][j] for i,j in enumerate(p))]
    assert clean == [(1,0,2), (1,2,0), (2,0,1)]


if __name__ == "__main__":
    for exponent in range(12, 101):
        check(1 << exponent)
    print("Interval sums, internal cycles, equal-order padding and punctured joins pass for 2^12 to 2^100.")
