"""Check a sparse dyadic phase obstruction for a two-anchor correction bank."""

from itertools import combinations


SIDE = 32
BASE = SIDE**2
R = 11
ALPHA = 88


def permute_digit(digit):
    row, column = divmod(digit, SIDE)
    return SIDE * column + row


def has_dyadic(lo, hi):
    # All bank increments are 2R and the base is 2 modulo 2R.
    power = 1 << (lo - 1).bit_length()
    while power <= hi:
        if power % (2 * R) == 2:
            return True
        power *= 2
    return False


if __name__ == '__main__':
    assert next(k for k in range(1, R) if pow(2, k, R) == 1) == 10
    digit_map = [permute_digit(i) for i in range(BASE)]
    assert len(set(digit_map)) == BASE
    checked = 0
    smallest = None
    largest = 0
    for i, j in combinations(range(BASE), 2):
        gap = j - i
        distance = gap + abs(digit_map[j] - digit_map[i])
        lower = ALPHA * distance + 2
        upper = lower + 2 * R * gap
        assert not has_dyadic(lower, upper)
        smallest = lower if smallest is None else min(lower, smallest)
        largest = max(largest, upper)
        checked += 1
    # The all-orders leading-digit estimate allows both trailing coordinates
    # to move by one digit-unit and bounds all extra bank corrections.
    assert ALPHA * (SIDE - 3) > 2 * BASE
    assert 2 * ALPHA + 2 * R + 2 < 2 * BASE
    print(f'one-digit endpoint pairs={checked}; minimum={smallest}; maximum={largest}')
    print(f'period=10; base={BASE}; all-order inequalities verified')
