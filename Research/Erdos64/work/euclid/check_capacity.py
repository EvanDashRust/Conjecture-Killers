"""Exhaust the two-resolution comparison in Activation section 3."""
from collections import Counter
from itertools import product
from functools import lru_cache


@lru_cache(None)
def assignments(masks, sizes):
    # Right boxes have specified capacity. Store every maximum left support.
    n = len(masks)
    best = -1
    chosen = set()
    def visit(i, used, free):
        nonlocal best, chosen
        if i == n:
            size = used.bit_count()
            if size > best:
                chosen.clear()
                best = size
            if size == best:
                chosen.add(used)
            return
        visit(i+1, used, free)
        for j in range(len(free)):
            if free[j] and (masks[i] >> j) & 1:
                f = list(free)
                f[j] -= 1
                visit(i+1, used | (1 << i), f)
    visit(0, 0, list(sizes))
    return best, sorted(chosen)


@lru_cache(None)
def covers(masks, sizes):
    good = []
    for right in range(1 << len(sizes)):
        cost = sum(c for j, c in enumerate(sizes) if right >> j & 1)
        left = sum(1 << i for i, mask in enumerate(masks) if mask & ~right)
        good.append((cost+left.bit_count(), left, right))
    return [t for t in good if t[0] == min(good)[0]]


info = Counter()
for word in product(range(3), repeat=9):
    # 0 = absent, 1 = coarse only, 2 = also present at fine resolution.
    x = [word[3*i:3*i+3] for i in range(3)]
    coarse = tuple(int(bool(r[0] or r[1])) + 2*int(bool(r[2])) for r in x)
    fine = tuple(sum(1 << j for j, u in enumerate(r) if u == 2) for r in x)
    for c in (1, 2):
        a, _ = assignments(coarse, (2*c, c))
        b, all_fine = assignments(fine, (c, c, c))
        assert b <= a
        info["instances"] += 1
        for value, left, right in covers(coarse, (2*c, c)):
            assert value == a
            for support in all_fine:
                missing = (left & ~support).bit_count()
                assert missing <= a-b
                info["comparisons"] += 1
                info["tight_positive"] += int(missing == a-b > 0)
                info["mixed"] += int(bool(left and right))

# Repeated physical y choices in boxes of unequal widths, all at capacity.
for p in product(range(1, 5), repeat=4):
    n = sum(p)
    c = 3
    v = []
    for size in p:
        v += [len(v)//c] * (size*c)
    for x in range(n):
        for y in range(x, n):
            assert sum(x <= u <= y for u in v) <= c*(y-x+2*max(p)+2)
            info["concentration"] += 1
for k in sorted(info):
    print(k, info[k])
