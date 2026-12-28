"""Physical and arithmetic controls for tripod_normalization and ordinary_log.

Use with Python 3.10+ and assertions enabled. The large universal constants
are proved by inequalities. The checks exercise underlying identities.
"""
from itertools import combinations
from math import gcd
from random import Random

rng = Random(640535)


def chain():
    # Construct the route from the retained and inserted adjacencies.
    # No traversal order or length is imposed during the path check.
    count = 0
    for k in range(1, 513):
        n = 2 * k + 4
        links = [(2 * s - 1, 2 * s + 2) for s in range(1, k + 1)]
        links += [(2, n), (n - 3, n - 1)]
        for _ in range(3):
            X = [0]
            for j in range(n + 1):
                X.append(X[-1] + rng.randrange(1, 10000))
            adj = [[] for _ in X]

            def add(a, b, cost):
                adj[a].append((b, cost))
                adj[b].append((a, cost))

            for j in range(0, n + 1, 2):
                add(j, j + 1, X[j + 1] - X[j])
            paid = 0
            for i, j in links:
                span = X[j] - X[i]
                cost = rng.randrange(1, span + 1)
                add(i, j, cost)
                paid += span - cost
            seen = {0}
            u = length = 0
            while u != n + 1:
                [(v, w)] = [(v, w) for v, w in adj[u] if v not in seen]
                length += w
                seen.add(v)
                u = v
            assert len(seen) == n + 2
            assert length - X[-1] == 2 * (X[n - 1] - X[2]) - paid
            count += 1
    print("Nested switches, both parities and all chain sizes through 512", count)


def partitions_nine():
    for p in combinations(range(1, 9), 2):
        first = (0,) + p
        rest = [i for i in range(9) if i not in first]
        for q in combinations(rest[1:], 2):
            second = (rest[0],) + q
            yield first, second, tuple(i for i in rest if i not in second)


def trees():
    # Each group of triples sharing one color uses a single private tree.
    # All centers have unit-tree distance to their group's common hub.
    total = valid = compression = rejected = 0
    for triples in partitions_nine():
        for colors in [(0, 1, 2), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 0, 0)]:
            if any(colors[i] == colors[j] and triples[i][2] >= triples[j][0]
                   for i, j in combinations(range(3), 2)):
                continue
            for shared in (True, False):
                for _ in range(4):
                    total += 1
                    X = [0]
                    for i in range(8):
                        X.append(X[-1] + rng.randrange(1, 10))
                    graph = [[] for _ in range(15)]

                    def link(a, b, w):
                        graph[a].append((b, w))
                        graph[b].append((a, w))

                    for i in range(8):
                        link(i, i + 1, X[i + 1] - X[i])
                    centers, owner = [0] * 9, [0] * 9
                    arms = [rng.randrange(1, 5) for i in X]
                    for i, triple in enumerate(triples):
                        center = 12 + colors[i] if shared else 9 + i
                        if not shared:
                            link(center, 12 + colors[i], 1)
                        for a in triple:
                            owner[a], centers[a] = colors[i], center
                            link(a, center, arms[a])
                    K = set()

                    def recurse(u, visited, length):
                        if u == 8:
                            K.add(X[-1] - length)
                            return
                        for v, w in graph[u]:
                            if (visited >> v) & 1 == 0:
                                recurse(v, visited | (1 << v), length + w)

                    recurse(0, 1, 0)

                    def saving(a, b):
                        d = arms[a] + arms[b] + 2 * (centers[a] != centers[b])
                        return X[b] - X[a] - d

                    if min(K) < 0 or any(saving(a, b) <= 0 for triple in triples
                                         for a, b in combinations(triple, 2)):
                        rejected += 1
                        continue
                    valid += 1
                    g = gcd(*K)
                    for a, b, c in triples:
                        assert saving(a, c) == saving(a, b) + saving(b, c) + 2 * arms[b]
                    for (_, b, _), (_, d, _) in combinations(triples, 2):
                        assert 2 * abs(X[b] - X[d]) >= g

                    # Compare interval scheduling with physical path DFS.
                    prefix = [0]
                    for j in range(len(X)):
                        best = prefix[-1]
                        for i in range(j):
                            if owner[i] == owner[j]:
                                value = saving(i, j)
                                assert value in K
                                best = max(best, prefix[i] + value)
                        prefix.append(best)
                    assert prefix[-1] <= max(K)
                    compression += len(set(colors)) < 3
    assert total == valid + rejected and min(valid, rejected, compression) > 0
    print("Trees tested, strictly shortening with longest P, shared, rejected")
    print(total, valid, compression, rejected)


def ledger():
    from fractions import Fraction as R
    eps = R(1, 10**6)
    base = 2**18
    assert 1 / eps >= 2 * base
    assert 8 * eps < R(1, 64) - R(1, 256) - R(1, base)
    assert 10 * eps < 1 - R(1, base)
    assert 2 * (514 + 6 + 4 * (514 + 6)) < base // 2
    assert 4 / eps < 10**7
    eta = R(1, 10**12)
    rho = R(1, 10**80)
    c0, sigma, c1 = R(1, 10**4), R(1, 10**30), R(1, 10**43)
    c4, c5 = R(1, 10**17), R(1, 10**61)
    assert eta < R(1, 4 * 1001**3)
    assert sigma < eta**2 * c0 and c1 < eta * min(c0, sigma)
    assert c4 <= eta / (402 * 8 * 2)
    assert c5 <= c1 * eta / (402 * 8 * 2)
    assert rho < min(c0 * eta**2, c4**3 * R(1, 10**13), c5 * eta)
    assert 4 * R(16, 3) / rho < 10**82
    assert 5 * 10**84 + 10**21 + 8 * 10**21 < 10**86
    print("Rank, measure and rail constants verified by rational arithmetic")


if __name__ == "__main__":
    assert __debug__
    chain()
    trees()
    ledger()
