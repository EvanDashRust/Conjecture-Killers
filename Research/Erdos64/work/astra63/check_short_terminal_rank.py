"""Finite controls for short_terminal_rank and short_terminal_carrier.

Exhaust small terminal path systems. Stress the promotion, damage and parity
claims on overlapping ears, including heavy saturation and reused open sites.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def pack(rows, score=None):
    dp = {0: 0}
    for p in rows:
        m = sum(1 << x for x in p)
        for u, w in tuple(dp.items()):
            if not m & u:
                x = 1 if score is None else score(p)
                dp[m | u] = max(dp.get(m | u, 0), w + x)
    return max(dp.values())


def rank(rows, X, Y):
    return pack([p for p in rows if
                 (p[0] in X and p[-1] in Y) or
                 (p[-1] in X and p[0] in Y)])


def powerset(vertices):
    for n in range(len(vertices)+1):
        for z in combinations(vertices, n):
            yield frozenset(z)


def rate(rows, T):
    return min((Fraction(rank(rows, X, T-X), len(X)) for X in powerset(T)
                if 0 < len(X) <= len(T)//2), default=Fraction(1))


def rank_tests(C, rng):
    T = frozenset(range(4))
    points = T | {4, 5}
    options = [(a, 4, b) for a, b in combinations(T, 2)]
    options.extend([(0, 1), (1, 2), (2, 3), (3, 0), (0, 4, 5, 2), (1, 5, 3)])
    for choice in range(1 << len(options)):
        rows = [p for j, p in enumerate(options) if choice >> j & 1]
        eta = rate(rows, T)
        C["path_systems"] += 1
        if not eta:
            continue
        C["positive_systems"] += 1
        for v in points:
            damaged = [p for p in rows if v not in p]
            S = T - {v}
            U = set()
            while len(S) > 1:
                A = next((A for A in powerset(S) if 0 < len(A) <= len(S)//2
                          and rank(damaged, A, S-A) < eta * len(A)/2), None)
                if A is None:
                    break
                S = S-A
                U.update(A)
                assert len(U) <= 2 * (1 + len(U)-len(A)) / eta
                if len(U) <= len(T)/2:
                    assert len(U) <= 2 / eta
                assert rank(rows, U, T-U) <= 1 + eta * len(U)/2
                C["pruning_steps"] += 1
        values = [rng.randrange(-15, 19) for _ in T]
        W = pack(rows, lambda p: (values[p[0]]-values[p[-1]])**2)
        for sign in (-1, 1):
            f = sorted((sign*x for x in values), reverse=True)
            g = [max(x-f[2], 0) for x in f]
            for i in (1, 2):
                a = (1-eta/2)*i
                j = -(-a.numerator // a.denominator)
                assert eta*i*(g[j-1]-g[i])**2 <= 2*W
                C["quantile_steps"] += 1

    for n in range(2, 301):
        for eta in (Fraction(1), Fraction(1, 2), Fraction(1, 3),
                    Fraction(5, 91), Fraction(1, 10**5)):
            c = 1-eta/2
            for i in range(1, n//2+1):
                j = min(i*c.denominator//c.numerator, n//2)
                assert i <= j and c*j <= i
                assert j == n//2 or (j+1)*c > i
                C["geometric_steps"] += 1


def connected(E, a, banned):
    seen = {a}
    q = [a]
    for v in q:
        for u in E.get(v, ()):
            if u not in seen and u not in banned:
                seen.add(u)
                q.append(u)
    return seen


def promotion(rng, C):
    for _ in range(800):
        rnum = 6
        roots = list(range(rnum))
        idx = roots.copy()
        parent = roots.copy()
        chi = [v % 2 for v in roots]
        for j in range(34):
            a = rng.randrange(len(parent))
            idx.append(idx[a])
            parent.append(a)
            chi.append(1-chi[a])
        S = set(range(len(idx)))
        base = set(roots)
        selected, load = [], Counter()
        cap = rng.randrange(2, 8)
        paths = []
        for j in range(60):
            u, v = rng.sample(sorted(S), 2)
            z = rng.sample(range(len(S), len(S)+18), rng.randrange(0, 4))
            paths.append((u, *z, v))
        # Include prescribed multi-arc simple paths.
        chains = []
        for j in range(26):
            support = rng.sample(sorted(S), rng.randrange(2, 7))
            mid = rng.sample(range(len(S), len(S)+18), len(support)-1)
            chain = [(a, x, b) for a, x, b in zip(support, mid, support[1:])]
            paths.extend(chain)
            chains.append(chain)

        def root(x):
            while x not in base:
                x = parent[x]
            return x

        def promote(x):
            while x not in base:
                base.add(x)
                x = parent[x]

        def valid(p):
            return all(load[x] < cap for x in p)

        for cross in (True, False):
            while True:
                choices = [p for p in paths if valid(p)
                           and (idx[p[0]] != idx[p[-1]]) == cross
                           and root(p[0]) != root(p[-1])
                           and (p[0] not in base or p[-1] not in base)]
                if not choices:
                    break
                p = rng.choice(choices)
                selected.append(p)
                load.update(p)
                promote(p[0])
                promote(p[-1])
                C["external_promotions" if cross else "local_promotions"] += 1
        good = [p for p in paths if valid(p) and root(p[0]) != root(p[-1])]
        assert all(p[0] in base and p[-1] in base for p in good)
        C["available_arcs"] += len(good)
        for Q in chains:
            if not all(valid(p) for p in Q):
                continue
            A = root(Q[0][0])
            B = root(Q[-1][-1])
            if A == B:
                continue
            use = [j for j, p in enumerate(Q) if root(p[0]) != root(p[-1])]
            assert use == list(range(use[0], use[-1]+1))
            assert Q[use[0]][0] == A and Q[use[-1]][-1] == B
            C["trimmed_chains"] += 1

        # Check two-connectivity of all promised active sites to the old core.
        E = {}
        def edge(a, b):
            E.setdefault(a, set()).add(b)
            E.setdefault(b, set()).add(a)
        for a in range(len(S)):
            if parent[a] != a:
                edge(a, parent[a])
        for a in roots:
            edge(a, (a+1) % rnum)
        for p in selected:
            for a, b in zip(p, p[1:]):
                edge(a, b)
        removes = [None] + rng.sample(sorted(set(E)-set(roots)), 4)
        for d in removes:
            damaged = set()
            if d in S:
                damaged.add(idx[d])
            for p in selected:
                a, b = idx[p[0]], idx[p[-1]]
                if d in p or (d in S and idx[d] in {a, b}):
                    damaged.update([a, b])
            kept = {x for x in base if idx[x] not in damaged}
            for z in rng.sample(sorted(E), 6):
                source = next(r for r in roots if r != z)
                assert kept - {z} <= connected(E, source, {z, d})
                C["damage_block_tests"] += 1

        # Pair-color witnesses must hit every inconsistent endpoint or overlap.
        def assigns(p):
            return {x: chi[p[0]] ^ (j & 1) for j, x in enumerate(p)}
        bits = {p: assigns(p) for p in good}
        proper = [p for p in good if bits[p][p[-1]] == chi[p[-1]]]
        single = set()
        for p in good:
            if p not in proper and not single.intersection(p):
                single.update(p)
        pairs = set()
        for p, q in combinations(proper, 2):
            if pairs.intersection(p) or pairs.intersection(q):
                continue
            if any(bits[p][x] != bits[q][x] for x in set(p) & set(q)):
                pairs.update(p)
                pairs.update(q)
        assign = {x: chi[x] for x in base}
        for p in good:
            if (single | pairs).intersection(p):
                continue
            for x, value in bits[p].items():
                assert assign.setdefault(x, value) == value
            C["surviving_color_arcs"] += 1


def main():
    C = Counter()
    rng = Random(6412231)
    rank_tests(C, rng)
    promotion(rng, C)
    for key, value in sorted(C.items()):
        print(key, value)


if __name__ == "__main__":
    main()
