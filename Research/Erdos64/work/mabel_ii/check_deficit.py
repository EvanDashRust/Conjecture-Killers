"""Exact checks for deficit.md. Run with Python >= 3.10 and assertions."""
from collections import deque
from itertools import combinations
from math import gcd, inf


def subsets(n):
    return [set(i for i in range(n) if mask >> i & 1) for mask in range(1, 1 << n)]


def add(a, b):
    return {x + y for x in a for y in b}


def cut(t, sources, sinks, c):
    """Unit split-vertex flow, with independent reachability check of the cut."""
    assert 0 in c and sources and sinks
    if (add(sources, c) & sinks):
        return inf, None, None
    big = t + 2
    ss, tt = 2*t+2, 2*t+3
    adj = [dict() for _ in range(tt+1)]

    def arc(i, j, w):
        adj[i][j] = w
        adj[j][i] = 0

    for i in range(t+1):
        arc(2*i, 2*i+1, big if i in sources | sinks else 1)
        for d in c:
            if d and i + d <= t:
                arc(2*i+1, 2*(i+d), big)
    for i in sources:
        arc(ss, 2*i, big)
    for i in sinks:
        arc(2*i+1, tt, big)
    value = 0
    while True:
        prev = {ss: None}
        q = deque([ss])
        while q and tt not in prev:
            x = q.popleft()
            for y, w in adj[x].items():
                if w and y not in prev:
                    prev[y] = x
                    q.append(y)
        if tt not in prev:
            break
        value += 1
        x = tt
        while x != ss:
            p = prev[x]
            adj[p][x] -= 1
            adj[x][p] += 1
            x = p
    removed = {i for i in range(t+1) if 2*i in prev and 2*i+1 not in prev}
    assert len(removed) == value and not (removed & (sources | sinks))
    a = sources.copy()
    for i in range(t+1):
        if i in a:
            a.update(i+d for d in c if i+d <= t and i+d not in removed)
    b = {t-x for x in set(range(t+1)) - add(a, c)}
    assert sources <= a and sinks <= {t-z for z in b}
    assert not (add(a, c) & {t-x for x in b})
    assert t+1-len(a)-len(b) == value
    return value, a, b


def exhaustive():
    queries = misses = instances = 0
    # Optimize over actual supermenus of the forced prices, independently of flow.
    # For fixed A the largest possible B is its reflected complement.
    for t in range(1, 6):
        universe = set(range(t+1))
        menus = subsets(t+1)
        for extra in [set()] + subsets(t):
            c = {0} | {x+1 for x in extra}
            possible = [(a, universe - add(a, c)) for a in menus]
            instances += sum(1 for _, holes in possible for b in menus if b <= holes)
            for s in menus:
                extensions = [(holes, t+1-len(a)-len(holes))
                              for a, holes in possible if a >= s]
                for f in menus:
                    optimum = min((v for h, v in extensions if f <= h), default=inf)
                    flow, _, _ = cut(t, s, f, c)
                    assert optimum == flow, (t, s, f, c, flow, optimum)
                    queries += 1
                    misses += flow != inf
    print("all menus, t=1..5, all prescribed nonempty source and sink sets")
    print("cut comparisons", queries, "finite", misses, "unprescribed misses", instances)


def reaches():
    tested = below = 0
    last_ratio = (0, None)
    for h in range(1, 11):
        for extras in [set()] + subsets(h-1):
            c = {0, h} | {x+1 for x in extras}
            g = gcd(*c)
            m, k = h//g, len(c)-1
            threshold = h * (3 + (2*m+k-1)//k)
            for delta in range(-2*h, 3*h+1, g):
                t = threshold + delta
                v, _, _ = cut(t, {0}, {t}, c)
                if delta >= 0:
                    assert v == k, (h, c, t, v, k)
                tested += 1
            # Include lengths below a full second block, where flow can be small.
            for t in range(h+g, min(2*h+1, threshold), g):
                v, _, _ = cut(t, {0}, {t}, c)
                if v < k:
                    below += 1
                    if t/threshold > last_ratio[0]:
                        last_ratio = (t/threshold, (sorted(c), t, threshold, v, k))
    print("all normalized sets of diameter 1..10, near reach", tested)
    print("short failures", below, "example C,t,threshold,flow,k", last_ratio[1])


def examples():
    for n in range(20, 50):
        for k in range(1, 10):
            a = set(range(n))
            c = set(range(k+1))
            t = 2*n+k-1
            assert t >= 5*k and t not in add(add(a, a), c)
            assert t + 1 - 2*len(a) == k
            assert 2*n not in add(add(a, a), {0, 1, 2*n+1})
        e = set(range(0, 2*n, 2))
        assert 2*n-1 not in add(add(e, e), {0, 2})
    # Kneser's step in all proper cyclic images of order <=9.
    count = 0
    for m in range(1, 10):
        for r in subsets(m):
            if 0 in r and gcd(m, *r) == 1:
                for s in subsets(m):
                    a = {x % m for x in add(r, s)}
                    if len(a) < m:
                        assert 2*(len(a)-len(s)) >= len(r)
                        count += 1
    assert cut(16, {0, 1}, {15, 16}, {0, 2})[0] == 2
    print("proper cyclic images", count, "multi-source improvement 2 > 1")
    print("sharpness, wrong residue, inadequate reach: PASS")


if __name__ == "__main__":
    assert __debug__
    exhaustive()
    reaches()
    examples()
