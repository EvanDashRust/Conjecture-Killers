"""Simultaneous endpoint shifts, clipping and remaining reserves."""
from itertools import product
from random import Random
from collections import Counter

rng = Random(649341)
out = Counter()


def power(t):
    return t >= 4 and t & (t-1) == 0


def consecutive(values):
    return max(values)-min(values)+1 == len(values)


for _ in range(8000):
    n = rng.randint(2, 4)
    d = [rng.randint(1, 15) for i in range(n)]
    t = sum(d)
    sigma = rng.randrange(5)
    w = rng.randint(2*sigma, 80)
    g = rng.randint(1, max(2, t-1))
    T = 1 << ((max(3, t+w+g)-1).bit_length()+rng.randint(0, 2))
    u = T-t-g
    l = u-w
    if l <= sigma or t+l <= T//2:
        continue
    eps = [[rng.randint(-sigma, sigma) for _ in range(3)] for __ in range(3)]
    eps[0][0] = 0
    # Each choice is an independent actual slot price, label by its list index.
    menus = []
    for i, m in enumerate(d):
        menu = [m]
        if rng.randrange(3):
            menu += [m+rng.randint(1, max(1, g//2))]
        if rng.randrange(2):
            menu += [m+w+g+sigma+rng.randrange(2, 10)]
        menus.append(sorted(menu))
    all_choices = list(product(*(range(len(menu)) for menu in menus)))
    def price(c):
        return sum(a[x] for a, x in zip(menus, c))
    def lower(c):
        return price(c)+l+eps[c[0]][c[-1]]
    if any(any(power(v) for v in range(lower(c), lower(c)+w+1)) for c in all_choices):
        continue
    low = []
    top = []
    for i, menu in enumerate(menus):
        threshold = w+1-2*sigma*(i in (0, n-1))
        k = next((j for j in range(1, len(menu)) if menu[j]-menu[j-1] > threshold),
                 len(menu))
        low.append(range(k))
        top.append(menu[k-1])
    S = sum(top)-t
    assert S <= g+sigma-1
    union = {x for c in product(*low) for x in range(lower(c), lower(c)+w+1)}
    assert consecutive(union) and max(union) < T
    out['products'] += 1
    out['nonadditive'] += eps[0][1]+eps[1][0] != eps[1][1]
    hard = 0
    for i, menu in enumerate(menus):
        r = S-top[i]+d[i]
        for idx, q in enumerate(menu):
            source = low.copy()
            source[i] = [idx]
            exterior = {x-q for c in product(*source) for x in range(lower(c), lower(c)+w+1)}
            assert consecutive(exterior)
            start = l+t-d[i]+sigma
            stop = u+t-d[i]+r-sigma
            assert min(exterior) <= start <= stop <= max(exterior)
            if q <= top[i]:
                new_gap = T-stop-q
                assert q+start > T//2 and new_gap > 0
                assert q+new_gap == t+g+sigma-(t-d[i])-r
            out['reserves'] += 1
        if w >= g+3*sigma-2:
            h = d[i]+g+w-sigma+1
            assert all(a <= top[i] or a >= h for a in menu)
            assert h-top[i] >= w-2*sigma+2+r
            hard += h <= max(2*top[i], 3*top[i]-4)
    if w >= g+3*sigma-2:
        assert hard <= (2*t+3*g+3*sigma-3)//(g+w-sigma+1)
        if w >= t+2*sigma:
            assert hard <= 2
        out['comparable'] += 1

# Sequentially enlarging clusters using a reserve spent in the preceding
# enlargement can leave a hole. This is an arithmetic control only.
values = {a+b+c for a, b, c in product((0, 1, 5), (0, 3), (0, 1))}
assert set(range(10))-values == {7}
print(dict(sorted(out.items())))
