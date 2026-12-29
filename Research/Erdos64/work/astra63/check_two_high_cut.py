"""Clique and physical column test for the case of two highs on each side."""

from collections import Counter
from itertools import combinations, permutations

# Each high block is the even-word space on five symbols.
EDGES = [2**i + 2**j for i, j in combinations(range(5), 2)]
PERMS = [
    tuple(EDGES.index((1 << p[i]) | (1 << p[j])) for i, j in combinations(range(5), 2))
    for p in permutations(range(5))
]
CROSSES = [[j for j, e in enumerate(EDGES) if not e & f] for f in EDGES]
LEGAL = set()
PATTERNS = [[] for _ in range(5)]
IMAGES = {}
for mask in range(1 << 10):
    active = [i for i in range(10) if mask >> i & 1]
    if all(EDGES[i] & EDGES[j] for i, j in combinations(active, 2)):
        LEGAL.add(mask)
        PATTERNS[len(active)].append(mask)
        IMAGES[mask] = [sum(1 << p[i] for i in active) for p in PERMS]


def profiles():
    # First-block fibers. Disjoint first edges force disjoint fibers
    # whose union still consists of pairwise intersecting second edges.
    def extend(x, tot):
        i = len(x)
        if i == 10:
            if any(tuple(x[j] for j in p) > x for p in PERMS):
                return
            yield x
            return
        hi = x[0] if x else 4
        for j in CROSSES[i]:
            if j < i:
                hi = min(hi, 4 - x[j])
        lo = max(0, 14 - tot - 4 * (9 - i))
        for nxt in range(lo, min(hi, 16 - tot) + 1):
            if tot + nxt + (9 - i) * (x[0] if x else nxt) >= 14:
                yield from extend(x + (nxt,), tot + nxt)

    yield from extend((), 0)


def families(profile):
    # The order only speeds up the recursion. At a new fiber
    # retain a least representative under permutations fixing
    # all previously chosen second-block fibers.
    chosen = {}

    def extend(todo, stabilizer):
        if not todo:
            yield tuple(
                EDGES[i] | (EDGES[j] << 5)
                for i in chosen
                for j in range(10)
                if chosen[i] >> j & 1
            )
            return

        def priority(i):
            return (sum(profile[j] for j in CROSSES[i] if j in chosen), profile[i])

        i = max(todo, key=priority)
        old = [chosen[j] for j in CROSSES[i] if j in chosen]
        for s in PATTERNS[profile[i]]:
            if any(s & t or (s | t) not in LEGAL for t in old):
                continue
            if any(IMAGES[s][j] < s for j in stabilizer):
                continue
            group = [j for j in stabilizer if IMAGES[s][j] == s]
            chosen[i] = s
            yield from extend([j for j in todo if j != i], group)
            del chosen[i]

    yield from extend([i for i, w in enumerate(profile) if w], range(120))


def valid(columns):
    # Only a new conflict through the last column can arise.
    last = set(columns[-1])
    neighbors = []
    for i, c in enumerate(columns[:-1]):
        common = last & c
        if len(common) > 1:
            return False
        if common:
            neighbors.append((i, next(iter(common))))
    for (i, x), (j, y) in combinations(neighbors, 2):
        if x == y:
            continue
        for k, c in enumerate(columns[:-1]):
            if k == i or k == j:
                continue
            if any(
                len({x, y, z, w}) == 4 for z in c & columns[i] for w in c & columns[j]
            ):
                return False
    return True


def cover(labels, left, right, count):
    special = frozenset(left | right)
    all_rows = set(labels) | special
    candidates = {}
    for u in special:
        options = []
        for v in all_rows:
            w = u ^ v
            if v < w and w in all_rows:
                options.append(frozenset((u, v, w)))
        if len(options) < 2:
            return
        candidates[u] = options
    count["all directions"] += 1

    def search(columns, need):
        count["nodes"] += 1
        if not any(need.values()):
            raise RuntimeError(f"Surviving necessary state {labels}, {columns}")
        best = None
        for x, left_qty in need.items():
            if not left_qty:
                continue
            opts = [
                t
                for t in candidates[x]
                if t not in columns and all(need[v] for v in t & special)
            ]
            if len(opts) < left_qty:
                return
            variants = list(combinations(opts, left_qty))
            if best is None or len(variants) < len(best):
                best = variants
        for group in best:
            updated = columns.copy()
            remaining = need.copy()
            for t in group:
                for v in t & special:
                    remaining[v] -= 1
                updated.append(t)
                if min(remaining.values()) < 0 or not valid(updated):
                    break
            else:
                search(updated, remaining)

    search([left, right], dict.fromkeys(sorted(special), 2))


def main():
    counts = {m: Counter() for m in range(14, 17)}
    stars = [frozenset(e for e in EDGES if e >> i & 1) for i in range(5)]
    for profile in profiles():
        count = counts[sum(profile)]
        count["profiles"] += 1
        for labels in families(profile):
            count["cliques"] += 1
            assert len(set(labels)) == sum(profile)
            for a, b in combinations(labels, 2):
                assert ((a ^ b) & 31).bit_count() == 2 or (
                    (a ^ b) >> 5
                ).bit_count() == 2
            for u in stars:
                for w in stars:
                    count["dummy pairs"] += 1
                    cover(labels, u, frozenset(x << 5 for x in w), count)
    for m, items in counts.items():
        print(f"n={m + 2}", dict(items), "zero survivors")


if __name__ == "__main__":
    main()
