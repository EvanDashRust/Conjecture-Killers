"""Finite controls for the live-cap and bare-link lemmas.

Pure Python. c is labelled 0 in capped graphs. The terminal pair for the
bare test is (0,1). Fixing labels in both cases costs no generality.
"""
from collections import Counter
from itertools import combinations
from math import gcd


def adjacencies(n):
    E = tuple(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        a = [0] * n
        while mask:
            i = (mask & -mask).bit_length() - 1
            x, y = E[i]
            a[x] |= 1 << y
            a[y] |= 1 << x
            mask &= mask - 1
        yield a


def sites(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1
        mask &= mask - 1


def edges(a, keep):
    for x in sites(keep):
        for y in sites(a[x] & keep & -(2 << x)):
            yield x, y


def reach(a, start, keep):
    visited = new = 1 << start
    while new:
        w = 0
        for x in sites(new):
            w |= a[x]
        new = w & keep & ~visited
        visited |= new
    return visited


def three_connected(a):
    n = len(a)
    if n < 4 or min(mask.bit_count() for mask in a) < 3:
        return False
    for i, j in combinations(range(n), 2):
        keep = ((1 << n) - 1) ^ ((1 << i) | (1 << j))
        if reach(a, next(sites(keep)), keep) != keep:
            return False
    return True


def paths(a, x, y, keep):
    if x == y:
        yield (x,)
        return
    keep &= ~(1 << x)
    for z in sites(a[x] & keep):
        for rest in paths(a, z, y, keep):
            yield (x,) + rest


def norm(x, y):
    return min(x, y), max(x, y)


def path_edges(path):
    return Counter(norm(x, y) for x, y in zip(path, path[1:]))


def check_path(a, p):
    assert p[0] != p[-1] and len(p) == len(set(p))
    assert all(a[x] >> y & 1 for x, y in zip(p, p[1:]))


def check_lift(a, C, x, y, Y, cnt):
    """Verify three tails and integral cancellation on one maximizing C."""
    full = (1 << len(a)) - 1
    ring = sum(1 << u for u in C)
    assert ring | Y == full and not ring & Y
    assert len(tuple(edges(a, ring))) == len(C)
    assert all(a[u] & Y for u in C)
    # A fan from the cap at 0, represented in reverse.
    fan = None
    tails = {u: tuple(paths(a, u, 0, Y | (1 << u))) for u in C}
    for r, s, t in combinations(C, 3):
        for p in tails[r]:
            for q in tails[s]:
                if set(p[:-1]) & set(q[:-1]):
                    continue
                for z in tails[t]:
                    if not set(z[:-1]) & (set(p[:-1]) | set(q[:-1])):
                        fan = (p, q, z)
                        break
                if fan:
                    break
            if fan:
                break
        if fan:
            break
    assert fan
    meet = {v: (i, l) for i, p in enumerate(fan) for l, v in enumerate(p[:-1])}

    def pairable(u):
        # Use a longest accessible tail to exercise splicing.
        p = max(tails[u], key=len)
        for j, z in enumerate(p[:-1]):
            if z in meet:
                i, l = meet[z]
                cnt["splices_away_from_ring"] += int(j > 0)
                return p[:j] + fan[i][l:], i
        return p, None

    a1, i = pairable(x)
    a2, j = pairable(y)
    a3 = next(p for h, p in enumerate(fan) if h != i and h != j)
    k = a3[0]
    assert k not in (x, y)
    r = C.index(k)
    cw = C[r:] + C[:r] + (k,)
    diffs = []
    for end, other in ((x, a1), (y, a2)):
        u = cw.index(end)
        first = a3[-2:0:-1] + cw[:u + 1] + other[1:-1]
        second = a3[-2:0:-1] + tuple(reversed(cw[u:])) + other[1:-1]
        for p in (first, second):
            check_path(a, p)
            assert 0 not in p and 0 in sites(a[p[0]]) and 0 in sites(a[p[-1]])
        assert first[0] == second[0] and first[-1] == second[-1]
        diff = path_edges(first)
        diff.subtract(path_edges(second))
        diffs.append(diff)
        cnt["actual_pairs_of_turns"] += 1
    diffs[0].subtract(diffs[1])
    nonzero = {k: v for k, v in diffs[0].items() if v}
    assert set(nonzero) == {norm(x, y)} and abs(nonzero[norm(x, y)]) == 2


def cap_certificates(a, cnt):
    full = (1 << len(a)) - 1
    cnt["caps"] += 1
    for x, y in edges(a, full ^ 1):
        cycles = []
        for C in paths(a, x, y, full ^ 1):
            if len(C) <= 2:
                continue
            ring = sum(1 << u for u in C)
            Y = reach(a, 0, full ^ ring)
            cycles.append((Y.bit_count(), C, Y))
        assert cycles
        best = max(k for k, C, Y in cycles)
        for t, C, Y in cycles:
            if t == best:
                check_lift(a, C, x, y, Y, cnt)
                cnt["maximizing_cycles"] += 1
        cnt["weighted_edges"] += 1


def bare_test(a, cnt):
    n = len(a)
    if min(x.bit_count() for x in a[2:]) < 2 or not min(a[:2]):
        return
    if any((a[i] & a[j]).bit_count() >= 2 for i, j in combinations(range(n), 2)):
        return
    full = (1 << n) - 1
    union = set()
    d = 0
    number_paths = 0
    for p in paths(a, 0, 1, full):
        d = gcd(d, len(p) - 1)
        number_paths += 1
        union.update(path_edges(p))
    if not d or union != set(edges(a, full)):
        return
    cnt["square_free_cores"] += 1
    if d & (d - 1) == 0:
        return
    cnt["odd_divisor"] += 1
    cnt["odd_divisor_nonpath"] += int(number_paths >= 2)
    assert any(a[x].bit_count() == a[y].bit_count() == 2 for x, y in edges(a, full ^ 3))


def controls():
    # The c-augmented cycle on twelve sites has six alternating live vertices.
    # The turn differences are multiples of 4, but the uncompressed edges
    # have length 1. Capping alone without the 3-connected skeleton fails.
    a = [0] * 13
    for i in range(12):
        u, v = i + 1, (i + 1) % 12 + 1
        a[u] |= 1 << v
        a[v] |= 1 << u
        if i % 2 == 0:
            a[u] |= 1
            a[0] |= 1 << u
    assert not three_connected(a)
    changes = 0
    for x, y in combinations(tuple(sites(a[0])), 2):
        lens = [len(p) - 1 for p in paths(a, x, y, (1 << 13) - 2)]
        assert len(lens) == 2
        changes = gcd(changes, abs(lens[1] - lens[0]))
    assert changes == 4 and 2 % changes
    wheel = [0] * 7
    for i in range(6):
        x, y = i + 1, (i + 1) % 6 + 1
        wheel[x] |= 1 | (1 << y)
        wheel[0] |= 1 << x
        wheel[y] |= 1 << x
    assert three_connected(wheel)
    cnt = Counter()
    cap_certificates(wheel, cnt)
    assert cnt["weighted_edges"] == 6
    print("C12 alternating cap: uncompressed test fails, six length-two skeleton links certified")


def main():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    total = Counter()
    for n in range(3, 7):
        counts = Counter()
        for a in adjacencies(n):
            counts["graphs"] += 1
            bare_test(a, counts)
            if three_connected(a):
                cap_certificates(a, counts)
        print(n, dict(sorted(counts.items())))
        total.update(counts)
    print("total", dict(sorted(total.items())))
    assert total["odd_divisor_nonpath"] and total["splices_away_from_ring"]
    controls()


if __name__ == "__main__":
    main()
