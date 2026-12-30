"""Finite checks for four_port_quadratic.md. Standard Python 3.10+."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product

from check_four_loss_girth import BASE


def dot(x, y):
    return (x & y).bit_count() & 1


def q(x):
    return int(x.bit_count() % 4 in (1, 2))


def edge(x):
    return x.bit_count() in (1, 2)


def control():
    tests = 0
    for E in (BASE, {(j, i) for i, j in BASE}):
        for omit in sorted(i for i, j in E if j == 2):
            rows = [
                sum(1 << j for i, j in E if a == i and (i, j) != (omit, 2))
                for a in range(8)
            ]
            local = [
                [x for x in range(256) if x | mask == mask and not q(x)]
                for mask in rows
            ]

            def sums(free, local=local, rows=rows):
                counts = [0] * 256
                masks = [0] * 256
                active = local[:]
                if free is not None:
                    active[free] = [
                        x for x in range(256) if x | rows[free] == rows[free]
                    ]
                for assignment in product(*active):
                    v = 0
                    for x in assignment:
                        v ^= x
                    counts[v] += 1
                    if free is not None:
                        masks[v] ^= assignment[free]
                return counts, masks

            counts, _ = sums(None)
            Q = [1 ^ (c % 2) for c in counts]
            assert Q[0] == 0
            for f in range(8):
                counts, pi = sums(f)
                assert counts[0] == 1 and all(c % 2 for c in counts)
                for y in range(256):
                    if y | rows[f] != rows[f]:
                        continue
                    assert pi[y] == y and Q[y] == q(y)
                    for x in range(256):
                        assert Q[x ^ y] ^ Q[x] ^ Q[y] == q(pi[x] ^ y) ^ q(pi[x]) ^ q(y)
                        tests += 1
    print("polar tests in both orientations and all trims", tests)


def price(k):
    return 1 if k == 1 else max(0, k - 2)


def census(L, A):
    def ok(t):
        return edge(t & 15) and (t < 16 or edge((t & 15) ^ L))

    T = (A, A ^ 16, A ^ 32, A ^ 48 ^ L)
    assert all(ok(x) for x in T)
    choices = [i for i in range(64) if ok(i)]
    masks = {v: sum(dot(v, j) << j for j in range(64)) for v in choices}
    need2 = need1 = full = 0
    for j in range(1, 64):
        c = price((j & 15).bit_count()) + int(sum(dot(j, v) for v in T) in (1, 2))
        if c == 0:
            need2 |= 1 << j
            full |= 1 << j
        if c <= 1:
            need1 |= 1 << j
    counts = Counter()
    for Z in combinations_with_replacement(choices, 4):
        a, b, c, d = (masks[r] for r in Z)
        if need1 & ~(a | b | c | d):
            continue
        if need2 & ~((a & b) | (a & c) | (a & d) | (b & c) | (b & d) | (c & d)):
            continue
        pairs = list(combinations(range(4), 2))
        O1 = set()
        O2 = set()
        for i, j in pairs:
            k, l = sorted({0, 1, 2, 3} - {i, j})
            if not ok(Z[i] ^ Z[j]):
                O1.add((i, j))
            if masks[Z[i]] & masks[Z[j]] & full & ~(masks[Z[k]] | masks[Z[l]]):
                O2.add((i, j))
        O = O1 | O2
        has_pair = any(
            (i, j) in O and (k, l) in O for (i, j), (k, l) in zip(pairs, pairs[::-1])
        )
        if not has_pair:
            assert not O1 and len(O) == 3 and len(set().union(*map(set, O))) == 3
        if L == 15:
            assert len(O) == 2 and has_pair
        if L == 14:
            assert len(O) >= 3 and has_pair
        counts[has_pair] += 1
    print("L", L, "A", A, "matching", counts[True], "only triangle", counts[False])


if __name__ == "__main__":
    control()
    for case in [(0, 1), (0, 3), (14, 2), (14, 6), (15, 3)]:
        census(*case)
