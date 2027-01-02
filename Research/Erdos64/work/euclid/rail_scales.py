"""Finite power-closing conditions on a simple alternating chain of private links."""
from functools import cache
from itertools import product
from collections import Counter

arms = (((2,), (3,)), ((3,), (2,)))
diagonal = (((2, 5), (3, 4)), ((3, 4), (2, 5)), ((3, 4), (3, 4)),
            ((3, 4, 5, 6), (4, 5)), ((4, 5), (3, 4, 5, 6)))


@cache
def addresses(row, col, reserve):
    data = []
    for i, j in ((0, 0), (1, 1), (0, 1)):
        x, y = (row, col)[i], (row, col)[j]
        close = {a+b+r for u, v in product((0, 1), repeat=2) for a in x[u]
                 for b in y[v] for r in ((0,) if u == v else reserve)}
        thru = {a+b for u in (0, 1) for a in x[u] for b in y[1-u]}
        data.append((i, j, sorted(close), sorted(thru)))
    return data


def certificate(d, a, b, x, y, reserve, cap=64):
    base = d-a-b
    assert base > 0
    if not base & (base-1):
        return 0, 'projection'
    h = (a, b)
    step = 2*base
    short = {}
    through = {}
    for i, j, same, via in addresses(x, y, reserve):
        r = 2 if i == j else 1
        length = r*base+h[i]+h[j]
        for plus in same:
            short.setdefault(length+plus, (r, i, j, plus))
        for plus in via:
            through.setdefault(length+plus, (r, i, j, plus))
    direct, both = set(short), set(through)
    for z in (1 << t for t in range(2, cap+1)):
        for L in sorted(direct):
            if L > z:
                break
            if (z-L) % step == 0:
                r, i, j, plus = short[L]
                r += 2*((z-L)//step)
                return r, 'single', z, (r, i, j, plus)
        for L in sorted(both):
            if L >= z:
                break
            for M in sorted(both):
                if L+M > z:
                    break
                if (z-L-M) % step == 0:
                    r, i, j, plus = through[L]
                    r += 2*((z-L-M)//step)
                    q = through[M]
                    return r+q[0], 'double', z, (r, i, j, plus), q
    return None


def scan(menu, reserve, limit):
    peaks = (0, ())
    for d in range(1, limit+1):
        for a, b in product(range((d+1)//2), repeat=2):
            for i, j in product(range(len(menu)), repeat=2):
                answer = certificate(d, a, b, menu[i], menu[j], reserve)
                if not answer:
                    return d, (a, b, i, j), peaks
                if answer[0] > peaks[0]:
                    peaks = (answer[0], (d, a, b, i, j, answer))
    return limit+1, (), peaks


if __name__ == "__main__":
    for inputs in ((arms, (3,)), (diagonal, (3, 6)), (diagonal[:3], (3, 6))):
        print(scan(*inputs, 40))
