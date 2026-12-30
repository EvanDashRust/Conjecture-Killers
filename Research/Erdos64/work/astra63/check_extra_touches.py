"""Finite controls for extra_touch_crossings. Run python -B check_extra_touches.py."""

from collections import Counter
from itertools import combinations, permutations


def order_pair(h):
    for seq in combinations(range(2*h), h):
        comp = tuple(v for v in range(2*h) if v not in seq)
        for order in permutations(range(h)):
            yield tuple(seq[k] for k in order), tuple(comp[k] for k in order)


def interval(pair):
    lo, hi = sorted((pair[0][0], pair[1][0]))
    while True:
        changed = False
        for a, b in zip(*pair):
            l, r = sorted((a, b))
            if l <= hi and r >= lo and (l < lo or r > hi):
                lo, hi = min(lo, l), max(hi, r)
                changed = True
        if not changed:
            return lo, hi


def check_turn(pair, lo, hi):
    h = len(pair[0])
    membership = [lo <= a <= hi for a in pair[0]]
    assert all((lo <= b <= hi) == active for b, active in zip(pair[1], membership))
    assert membership[0]
    # One private site on each edge of each record. The two initial
    # sites certify traversal of the full initial arcs in any simple route.
    u, v = 4*h, 4*h+1
    active = {2*h, 3*h}
    graph = [[] for _ in range(4*h+2)]
    def edge(a,b):
        graph[a].append(b)
        graph[b].append(a)
    for t in range(lo, hi):
        edge(t,t+1)
    for b, record in enumerate(pair):
        for j, a in enumerate(record):
            w = (2+b)*h+j
            edge(w, a)
            edge(w, record[j+1] if j+1 < h else u+b)

    def path(x, seen, used):
        if x == v:
            return used
        return any(path(y, seen | (1 << y), used or y in active)
                   for y in graph[x] if not seen & (1 << y))
    assert path(u, 1 << u, False), (pair, lo, hi)
    return sum(membership)


def main():
    for h in range(1, 6):
        counts = Counter()
        turns = 0
        for pair in order_pair(h):
            a,b = pair
            lo,hi = interval(pair)
            counts[check_turn(pair,lo,hi)] += 1
            # A bin pair with equal left/inside/right pattern on the
            # contact roles always swallows the entire object on A.
            for l in range(min(a[0], b[0])+1):
                for r in range(max(a[0], b[0]),2*h):
                    state = lambda x: (x >= l) + (x > r)
                    if all(state(x)==state(y) for x,y in zip(a,b)):
                        assert l <= lo and r >= hi
                        if l != lo or r != hi:
                            check_turn(pair,l,r)
                        turns += 1
        print("contacts", h, "pairs", sum(counts.values()),
              "tested turns", turns, "component sizes", sorted(counts.items()))
    # Rounding in fixed-cap activation. It suffices to take p at its
    # minimum, since both sides of each comparison scale linearly in p.
    for jm in range(1,10001):
        p=4
        T=8*jm*p
        k0=161*jm
        q=200*jm*k0
        assert k0*p>4*5*T and q*p>4*4*k0*T
    print("fixed cap insertion tests", 10000)

if __name__ == '__main__':
    main()
