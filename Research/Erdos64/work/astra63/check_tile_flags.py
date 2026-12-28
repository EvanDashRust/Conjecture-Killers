"""Finite checks of two interfaces in true_tiles.md and rim_flags.md.

No examples of complete admissible bodies are asserted.
"""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def addition(menu, values):
    return {a + b for a in menu for b in values}


def dyadic_hit(costs, count):
    low, high = min(costs), max(costs)
    if high > 2 * low:
        p = 1 << (low - 1).bit_length()
        assert p >= 4 and p in costs
        count["strict_hits"] += 1


def tile_check():
    rng = Random(74015)
    result = Counter()
    for _ in range(450):
        k = rng.randint(2, 8)
        R = rng.randint(5, 17)
        n = rng.randint(7, 24)
        # Arbitrary successful test pairs or bare fallback k.
        pairs = []
        for _ in range(n):
            lo = rng.randint(1, min(4, R))
            hi = rng.randint(lo, R)
            if hi - 2 * lo < -k or rng.random() < 0.2:
                pairs.append((k, k, True))
            else:
                pairs.append((lo, hi, False))
        # Step-two reserve of same parity displacement, even support count.
        w = 2 * ((R + 2) // 2)
        shift = rng.randrange(2)
        support = [(a, 1 + (a - 1 + shift) % 2) for a in
                   (rng.randint(1, 9) for _ in range(w))]
        bare_res = sum(a for a, _ in support)
        old = bare_res + n * k
        extra = old % 2
        lower = sum(b for _, b in support)
        assert lower % 2 == bare_res % 2
        costs = set(range(lower, lower + 2 * w + 1, 2))
        # Entirely bare rim. Each parity class drops at most one test.
        live = defaultdict(list)
        original = extra
        for a, b, fallback in pairs:
            if fallback:
                original += k
            else:
                live[a % 2, b % 2].append((a, b))
        lost = 0
        for group in live.values():
            if len(group) % 2:
                group.pop()
                original += k
                lost += 1
            for i in range(0, len(group), 2):
                (a, b), (c, d) = group[i:i+2]
                costs = addition(costs, {a + c, b + d})
                assert len(costs) * 2 == max(costs) - min(costs) + 2
        assert lost <= 4
        costs = addition(costs, {original})
        assert costs == set(range(min(costs), max(costs) + 1, 2))
        assert all(x % 2 == 0 for x in costs)
        dyadic_hit(costs, result)
        result["bare_even"] += 1
        # Step-two reserve and an untouched nonbare edge of width one.
        costs = addition(set(range(lower, lower + 2 * w + 1, 2)), {1, 2})
        for a, b, fallback in pairs:
            costs = addition(costs, {a, b})
        assert costs == set(range(min(costs), max(costs) + 1))
        dyadic_hit(costs, result)
        result["parity_fill"] += 1
        # Unit reserve and arbitrary endpoint profiles.
        costs = set(range(3, 3 + 2 * R + 3))
        for a, b, fallback in pairs:
            costs = addition(costs, {a, b})
        assert costs == set(range(min(costs), max(costs) + 1))
        dyadic_hit(costs, result)
        result["unit"] += 1
    print("Tile arithmetic", dict(result))


def outside_ears(E, m):
    # Enumerate all rim-return vertex sets by depth first search.
    adj = defaultdict(set)
    for x, y in E:
        adj[x].add(y)
        adj[y].add(x)
    out = set()

    def visit(u, mask):
        if u < m:
            if mask:
                out.add(mask | 1 << u)
                return
        mask |= 1 << u
        for x in adj[u]:
            if not (mask >> x) & 1:
                visit(x, mask)
    for start in range(m):
        visit(start, 0)
    return out


def flag_check():
    rng = Random(90312)
    count = Counter()
    for n in range(7, 13):
        for _ in range(90):
            m = rng.randrange(3, min(n, 8))
            E = {(i, (i + 1) % m) for i in range(m)}
            E = {tuple(sorted(p)) for p in E}
            for i in range(m, n):
                E.add((rng.randrange(i), i))
            E.update(p for p in combinations(range(n), 2) if rng.random() < 0.08)
            A = (1 << m) - 1
            dist = [0 if i < m else n for i in range(n)]
            for j in range(n):
                for x, y in E:
                    dist[x] = min(dist[x], dist[y] + 1)
                    dist[y] = min(dist[y], dist[x] + 1)
            far = sum(1 << i for i, d in enumerate(dist) if d >= 2)
            trials = [P for P in outside_ears(E, m) if P & far]
            if not trials:
                continue
            states = {0: 0}
            for P in trials:
                for mask, h in list(states.items()):
                    if mask & P:
                        continue
                    states[mask | P] = max(states.get(mask | P, 0), h + 1)
            packing = max(states.values())
            X = min((mask for mask in range(1 << n)
                     if all(mask & P for P in trials)), key=int.bit_count)
            assert X.bit_count() <= 2 * packing
            count["rim_touched"] += bool(X & A)
            count["nonrim_touched"] += bool(X & ~A)
            kept = {e for e in E if all(not (X >> x) & 1 for x in e)}
            kept.update((i, (i + 1) % m) for i in range(m))
            assert all(not P & far for P in outside_ears(kept, m))
            # No restored hit site can serve as an off-rim ear end.
            assert all(not (P & X) for P in outside_ears(kept, m) if P & ~A)
            count["nonempty_families"] += 1
            count["returns"] += len(trials)
    print("Restored rim cuts", dict(count))


if __name__ == "__main__":
    tile_check()
    flag_check()
