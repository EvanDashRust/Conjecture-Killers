"""Independent check by translating simple edge-labeled cycles through one origin."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def inspect(width, layers, twist):
    n = width * layers

    def plus(i, j):
        x, y = divmod(i, width)
        u, v = divmod(j, width)
        carry, row = divmod(x + u, layers)
        return row * width + (y + v + carry * twist) % width

    def point(x, y):
        carry, row = divmod(y, layers)
        return row * width + (x + carry * twist) % width

    # C is the identity matching. The two freely ordered translations represent A,B.
    shifts = (0, point(1, 0), point(0, 1))
    adj = [[] for _ in range(2 * n)]
    for i in range(n):
        for label, shift in enumerate(shifts):
            j = n + plus(i, shift)
            edge = i * 3 + label
            adj[i].append((j, edge))
            adj[j].append((i, edge))

    patterns = []
    for u in range(3):
        for e in range(2):
            if u > n or n > 8 * (u + e):
                continue
            # Anchor a removed right vertex if possible; otherwise anchor the edge.
            sitesets = [(0,) + t for t in combinations(range(1, n), u - 1)] if u else [()]
            for sites in sitesets:
                origins = (range(n) if u else [0]) if e else [-1]
                for origin in origins:
                    if origin not in sites:
                        patterns.append((sites, origin))
    alive = (1 << len(patterns)) - 1
    by_site = [sum(1 << i for i, (s, _) in enumerate(patterns) if x in s) for x in range(n)]
    by_edge = [sum(1 << i for i, (_, o) in enumerate(patterns) if x == o) for x in range(n)]
    adds = [[plus(i, j) for j in range(n)] for i in range(n)]
    known = set()

    def witness(vertices, edges):
        nonlocal alive
        right = tuple(sorted(v - n for v in vertices if v >= n))
        identity = tuple(sorted(e // 3 for e in edges if e % 3 == 0))
        if (right, identity) in known:
            return
        known.add((right, identity))
        for trans in adds:
            blocked = 0
            for v in right:
                blocked |= by_site[trans[v]]
            for v in identity:
                blocked |= by_edge[trans[v]]
            alive &= blocked
            if not alive:
                return

    def circuits(length, vertices, edges):
        for z, edge in adj[vertices[-1]]:
            if edges and edge == edges[-1]:
                continue
            if len(vertices) == length:
                if z == 0 and edge != edges[0]:
                    witness(vertices, edges + [edge])
            elif z not in vertices:
                circuits(length, vertices + [z], edges + [edge])
            if not alive:
                return

    for length in (2, 4, 8, 16):
        if alive and length <= 2 * n:
            circuits(length, [0], [])
    return {(len(sites), int(origin >= 0)) for i, (sites, origin) in enumerate(patterns) if alive >> i & 1}


def projection():
    folder = Path(__file__).parent
    rec = json.loads((folder / "reciprocal_smooth_32.json").read_text())
    donor = json.loads((folder / rec["donor"]).read_text())
    old, xlab, ylab = donor["cols"], donor["xlabels"], donor["ylabels"]
    n = len(old)
    special = {x for x in range(n) if xlab[x] in (4, 7) and any(ylab[y] == 3 for y in old[x])}
    exposed, = (x for x in range(n) if xlab[x] in (4, 7) and len(old[x]) == 2)
    assert len(special) == 2 and exposed not in special
    sheets = xlab.count(1) + xlab.count(2)
    for smooth in rec["smoothings"]:
        midpoints = {}
        for x, y in smooth["smoothed_edges"]:
            midpoints.setdefault(y - n, []).append(x)
        kept = 0
        for y, ends in midpoints.items():
            a, = (x for x in ends if xlab[x] in (1, 2))
            c, = (x for x in ends if xlab[x] in (4, 7))
            if c in special or (c == exposed and ylab[y] in (4, 7)):
                continue
            assert y in old[a] and y in old[c] and a != c
            kept += 1
        assert kept == 3 * sheets - 7
    print("physical projection on archived donor:", len(rec["smoothings"]), "smoothings,", kept, "private surviving two-edge routes each")


def main():
    projection()
    survivors = Counter()
    count = 0
    for n in range(1, 25):
        for width in range(1, n + 1):
            if n % width:
                continue
            for twist in range(width):
                count += 1
                for budget in inspect(width, n // width, twist):
                    survivors[budget, n] += 1
    print("ordered transitive commuting translation models checked:", count)
    print("exact orbit budgets and surviving isomorphism-class counts")
    best = {}
    for u in range(3):
        for e in range(2):
            by_order = {n: survivors[(u, e), n] for n in range(1, 25) if survivors[(u, e), n]}
            best[u, e] = max(by_order, default=0)
            print((u, e), by_order)
    # Unbounded knapsack with unused budget allowed. Every nonempty orbit costs at least one edit.
    global_best = {(0, 0): 0}
    for u in range(3):
        for e in range(2):
            if u + e:
                global_best[u, e] = max(best.get((i, j), 0) + global_best[u-i, e-j]
                                         for i in range(u+1) for j in range(e+1) if i+j)
    print("best total sheet counts:", global_best)
    assert global_best == {(0, 0): 0, (0, 1): 0, (1, 0): 1, (1, 1): 2, (2, 0): 3, (2, 1): 6}


if __name__ == "__main__":
    main()
