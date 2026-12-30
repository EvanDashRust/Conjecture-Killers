"""Menu enumeration for rank_six.md. Standard Python 3.10+."""

from collections import Counter
from itertools import combinations
from itertools import combinations_with_replacement as choose

EDGES = list(combinations(range(7), 2))
FULL = (1 << 21) - 1


def words():
    generators = [
        sum((1 << j) for j, e in enumerate(EDGES) if i in e) for i in range(6)
    ]
    A = [0]
    for v in generators:
        A += [v ^ w for w in A]
    assert len(set(A)) == 64
    assert {v.bit_count() for v in A} == {0, 6, 10, 12}
    A += [FULL ^ w for w in A]
    assert len(set(A)) == 128
    assert {v.bit_count() for v in A} == {0, 6, 9, 10, 11, 12, 15, 21}
    return A


def omitted_connected_nonbipartite(F):
    adj = [[] for _ in range(7)]
    m = FULL ^ F
    while m:
        e = m & -m
        m ^= e
        i, j = EDGES[e.bit_length() - 1]
        adj[i].append(j)
        adj[j].append(i)
    color = [-1] * 7
    color[0] = 0
    queue = [0]
    odd = False
    for i in queue:
        for j in adj[i]:
            if color[j] == -1:
                color[j] = 1 - color[i]
                queue.append(j)
            elif color[j] == color[i]:
                odd = True
    return len(queue) == 7 and odd


def census():
    A = words()
    nonempty = A[1:]
    seen = bytearray(1 << 21)
    counts = Counter()
    for x in range(1 << 21):
        if seen[x]:
            continue
        menu = set()
        for z in A:
            F = x ^ z
            assert not seen[F]
            seen[F] = 1
            adm = not any(F & w == w for w in nonempty)
            assert adm == omitted_connected_nonbipartite(F)
            if adm:
                menu.add(F.bit_count())
        counts[tuple(sorted(menu))] += 1
    assert all(seen) and sum(counts.values()) == 16384
    assert counts.pop((0,)) == 1
    assert len(counts) == 12
    return counts


def reaches(menu, d):
    return any((a + d) & (a + d - 1) == 0 for a in menu)


def interval_advantage(S):
    def endpoint(a):
        b = a
        while b + 1 in S:
            b += 1
        return b

    return max(endpoint(a) - 2 * a for a in S)


def main():
    counts = census()
    print("cosets 16384, nonzero menu types", len(counts))
    for menu, count in sorted(counts.items()):
        print(menu, count)
        assert all(reaches(menu, d) for d in range(4))
        assert reaches(menu, 4) == (1 not in menu)
    assert counts[(1, 5, 8, 9, 10, 11, 14)] == 21
    for k in [2, 3]:
        ranges = []
        for menus in choose(counts, k):
            S = {0}
            for m in menus:
                S = {x + y for x in S for y in m}
            ranges.append(interval_advantage(S))
        print("k", k, "sums", len(ranges), "minimum interval advantage", min(ranges))
        assert min(ranges) >= 2 * k


if __name__ == "__main__":
    main()
