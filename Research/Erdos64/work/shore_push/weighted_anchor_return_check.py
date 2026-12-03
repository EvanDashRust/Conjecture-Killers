"""Check the actual three-row return on a finite family of nonuniform walls.

This tests the geometry and residue calculation. The added example arms have
degree-two interiors, so none is evidence of an unrestricted counterexample.
"""

from hashlib import sha256
from itertools import combinations
import json


def site(i, j, color):
    return (color, i, j)


def row_piece(j, start, finish):
    step = 1 if start <= finish else -1
    return [site(n // 2, j, 'BW'[n % 2])
            for n in range(start, finish + step, step)]


def column_piece(i, j, h):
    result = [site(i, j, 'W')]
    for y in range(j + 1, h + 1):
        result.append(site(i, y, 'B'))
        if y < h:
            result.append(site(i, y, 'W'))
    return result


def path(*pieces):
    result = list(pieces[0])
    for piece in pieces[1:]:
        assert result[-1] == piece[0]
        result.extend(piece[1:])
    return result


def physical_weight(a, b):
    if a[0] not in ('B', 'W') or b[0] not in ('B', 'W'):
        return 1
    black, white = (a, b) if a[0] == 'B' else (b, a)
    assert black[0] == 'B' and white[0] == 'W'
    _, i, j = white
    delta = (black[1] - i, black[2] - j)
    if delta == (0, 0):
        return 1
    if delta == (1, 0):
        return 1 + 2 * ((i + j) % 2)
    assert delta == (0, 1)
    return 1 + 2 * (i % 2)


def expansion(walk):
    physical = [walk[0]]
    for a, b in zip(walk, walk[1:]):
        weight = physical_weight(a, b)
        endpoints = tuple(sorted((a, b)))
        for i in range(1, weight):
            position = i if a == endpoints[0] else weight - i
            physical.append(('link', endpoints, position))
        physical.append(b)
    return physical


def check(orientation, i, j, dyadic, h, top, right):
    bottom = 0
    left = 0
    # The B-column key is even. An E link begins at B_i or W_(i-1).
    def start(index):
        return 2 * index - orientation

    def through(index):
        x, y = row_piece(bottom, start(index), start(index) + 1)
        return [x] + [('arm', index, n) for n in range(1, 5)] + [y]

    earlier, later = through(i), through(j)
    ear = [earlier[2]] + [('ear', n) for n in range(1, dyadic)] + [later[2]]
    right_tail = later[2:]
    right_leg = row_piece(bottom, start(j) + 1, 2 * right + 1)
    upper_pairs = [(2 + 4 * k, 4 + 4 * k) for k in range(5)]

    middle = [site(left, h, 'B')]
    last = 2 * left
    for a, b in upper_pairs:
        middle = path(middle, row_piece(h, last, 2 * a + 1),
                      column_piece(a, h, top), row_piece(top, 2 * a, 2 * b),
                      column_piece(b, h, top)[::-1])
        last = 2 * b + 1
    middle = path(middle, row_piece(h, last, 2 * right))
    lower_arch = path(column_piece(left, bottom, h), middle,
                      column_piece(right, bottom, h)[::-1])
    one_arch = path(column_piece(left, bottom, h),
                    row_piece(h, 2 * left, 2 * right),
                    column_piece(right, bottom, h)[::-1])
    assert (len(expansion(one_arch)) - 1) % 6 == 4
    assert (len(expansion(lower_arch)) - 1) % 6 == 0

    left_leg = [site(left, bottom, 'W')]
    last = 2 * left + 1
    for spare in (2, 4, 6, 8, 10):
        left_leg = path(left_leg, row_piece(bottom, last, start(spare)),
                        through(spare))
        last = start(spare) + 1
    left_leg = path(left_leg, row_piece(bottom, last, start(i)))
    walk = path(ear, right_tail, right_leg, lower_arch[::-1], left_leg,
                earlier[:3])
    physical = expansion(walk)
    assert physical[-1] == physical[0]
    length = len(physical) - 1
    assert len(set(physical[:-1])) == length
    assert length % 6 == dyadic % 6
    return length


def main():
    digest = sha256()
    hits = []
    count = 0
    for orientation in (0, 1):
        for i, j in combinations((12, 14, 16), 2):
            for dyadic in (4, 8, 16, 32):
                for h, top in ((3, 6), (3, 9), (6, 9)):
                    for right in range(24, 90, 2):
                        params = (orientation, i, j, dyadic, h, top, right)
                        length = check(*params)
                        digest.update((json.dumps([params, length]) + '\n').encode())
                        if length & (length - 1) == 0:
                            hits.append([params, length])
                        count += 1
    print(json.dumps({'cases': count, 'verified_dyadic_examples': len(hits),
                      'first_by_length': {n: next(p for p, v in hits if v == n)
                                          for n in sorted({v for _, v in hits})},
                      'sha256': digest.hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
