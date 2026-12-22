"""Small finite checks of the image counts in mixed_aligned.md. Python 3."""
from itertools import product

OPTIONS = ((), (1,), (4,), (8,), (2, 5), (2, 9))
S = 16


def allowed(row):
    # Directly accumulate both unit rails and both end prices.
    for i, a in enumerate(row):
        for j in range(i + 1, len(row)):
            for c, d in product(a, row[j]):
                length = (j-i) + c + (j-i) + d
                if length in (4, 8, 16, 32, 64, 128):
                    return False
    return True


def extend(row, n):
    if len(row) == n:
        yield row
        return
    blocked = set()
    for gap, option in enumerate(row[::-1], 1):
        for c in option:
            blocked.update(d - gap*2 - c for d in (4, 8, 16, 32))
    for choice in OPTIONS:
        if all(c not in blocked for c in choice):
            yield from extend(row+(choice,), n)


def test(row):
    n = len(row)
    U = {i for i, r in enumerate(row) if r == (1,)}
    W = set(range(n)) - U
    g = n - 2*len(U) + 1
    E = {i:r[0]//2 for i, r in enumerate(row) if r and i not in U}
    A = {i+a for i, a in E.items()}
    B = {i-a for i, a in E.items()}
    F = {j+S for j in B}
    assert len(A|F) == 2*len(E)
    assert g >= 0
    for sign, images in ((1, A), (-1, B)):
        bad = {i for i in W if i+sign not in U}
        assert len(bad) <= g
        extra = []
        for i, a in E.items():
            if i in bad:
                continue
            if a == 1:
                j = i + sign*((row[i][1]-1)//2)
                assert j not in U and j-sign not in U
                extra.append(j)
            else:
                assert i+sign*a not in U
        assert len(extra) == len(set(extra)) <= g+S//4
        assert len(images & U) <= len(bad)+len(extra)
    assert len({w for w in B if w not in U and w+S in U}) <= g+S//4
    assert 2*len(E) <= n-len(U)+5*g+2*S
    h = row.count(())
    assert n <= 22*h+13*S+10
    if all(len(t) <= 1 for t in row):
        assert n <= 14*h+8*S+6


if __name__ == '__main__':
    literal = {row for row in product(OPTIONS, repeat=6) if allowed(row)}
    assert literal == set(extend((), 6))
    print('literal vs recursive at 6:', len(literal))
    for n in (6, 8):
        count = full = 0
        for row in extend((), n):
            test(row)
            count += 1
            full += int(() not in row)
        print('length', n, 'valid', count, 'full', full)
    # Examples extending beyond the image shift, including a negative minus image.
    for opt in OPTIONS[1:]:
        for d in range(1, 25):
            row = tuple(opt if (i % d == 0) else () for i in range(72))
            if allowed(row):
                test(row)
    print('long regular samples checked')
