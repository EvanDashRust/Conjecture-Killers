"""Finite controls for the positive-pair extraction in positive_matching.md."""

import itertools
from random import Random

RNG = Random(640483)


def paths(graph, source, target):
    todo = [(source,)]
    while todo:
        trail = todo.pop()
        if trail[-1] == target:
            yield trail
        else:
            todo.extend(trail + (w,) for w in graph[trail[-1]] if w not in trail)


def cores():
    exact = legal = 0
    for n in range(2, 7):
        edges = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            if mask.bit_count() < n - 1:
                continue
            graph = [set() for _ in range(n)]
            for i, (u, v) in enumerate(edges):
                if mask >> i & 1:
                    graph[u].add(v)
                    graph[v].add(u)
            menus = list(paths(graph, 0, 1))
            if len(set(map(len, menus))) != 1:
                continue
            if len(set().union(*(set(p) for p in menus))) != n:
                continue
            exact += 1
            if any(len(graph[i] & graph[j]) >= 2 for i, j in edges):
                continue
            marks = [i for i in range(2, n) if len(graph[i]) == 2]
            if any(graph[i] & graph[j] for i, j in itertools.combinations(marks, 2)):
                continue
            assert n <= 4 and mask.bit_count() == n - 1
            legal += 1
    return exact, legal


def triples():
    options = [(1, 1), (2, 3)] + [(j, 2 * j + 1) for j in range(1, 65)]
    count = 0
    for arms in itertools.product(options, repeat=3):
        witness = False
        for i, j in ((0, 1), (1, 2), (0, 2)):
            low = arms[i][0] + arms[j][0] + j - i
            high = arms[i][1] + arms[j][1] + j - i
            if (1 << (low - 1).bit_length()) <= high:
                witness = True
                break
        assert witness
        count += 1
    return count


def lca(a, b):
    # Integer labels 0 through 2^k-1 with ordinary halves.
    bits = (a ^ b).bit_length()
    start = a >> bits << bits
    return start, start + (1 << (bits - 1)), start + (1 << bits)


def scan(rows):
    bad = set()
    minimum = 10**10
    owner = None
    signatures = set()
    for x, partners, i in sorted(rows):
        if max(partners) > minimum:
            assert owner != i
            sig = 2 * (minimum - x)
            assert sig > 0 and sig not in signatures
            signatures.add(sig)
            bad.add(i)
        if min(partners) < minimum:
            minimum, owner = min(partners), i
    return bad


def nested():
    original = retained = remote_num = 0
    for _ in range(2000):
        n = 128
        priority = RNG.sample(range(n), 100)
        rows = []
        remote = set()
        for a, b in zip(priority[::2], priority[1::2]):
            x, y = sorted((a, b))
            contacts = {x, y} | set(RNG.sample(range(n), RNG.randrange(3)))
            for h in contacts - {x, y}:
                if h < x and lca(h, y)[1] <= x:
                    remote.add(h)
                if h > y and lca(h, x)[1] > y:
                    remote.add(h)
            rows.append((x, y, contacts))
        original += len(rows)
        remote_num += len(remote)
        groups = {}
        for i, (x, y, contacts) in enumerate(rows):
            if x in remote or y in remote:
                continue
            lo, mid, hi = lca(x, y)
            rest = contacts - remote
            assert all(lo <= v < hi for v in rest)
            left = [v for v in rest if v < mid]
            right = [v for v in rest if v >= mid]
            groups.setdefault((lo, mid), []).append((x, y, left, right, i))
        for rs in groups.values():
            bad = scan([(x, right, i) for x, _, _, right, i in rs])
            bad |= scan([(-y, [-u for u in left], i) for _, y, left, _, i in rs])
            surviving = sorted(row for row in rs if row[-1] not in bad)
            retained += len(surviving)
            for a, b in itertools.pairwise(surviving):
                assert max(a[2]) <= min(b[2])
                assert min(a[3]) >= max(b[3])
            for row in surviving:
                touched = 0
                for other in surviving:
                    if row == other:
                        continue
                    if any(
                        max(min(row[i]), min(other[i])) <= min(max(row[i]), max(other[i]))
                        for i in (2, 3)
                    ):
                        touched += 1
                assert touched <= 8
    return original, remote_num, retained


def capacities():
    for ell in range(128, 1025):
        # All counts are multiplied by L^200 / m except where noted.
        scale = ell**200
        h = 10**9 * ell
        assert 147480 * ell + 5 + 3 < 10**6 * ell
        assert 10**6 * ell + 4 * (scale // ell**4) <= 5 * (scale // ell**4)
        assert (1 + 4 * ell) * 5 * scale // ell**4 <= 25 * (scale // ell**3)
        assert scale // 6 - 1 > 125 * (scale // ell**2)
        count = (scale // ell**4 - 10 * ell) // (9 * ell)
        assert count >= scale // (20 * ell**5)
        count -= 1 + scale // ell**10 + 2 * h * ell + 8192 * scale // ell**10
        assert count // ell >= scale // (40 * ell**6)
        # D >= L^190. The aggregate bin loss is O(m/D + m/L^9).
        count = count // ell - 260 * scale // ell**190 - 260 * scale // ell**9
        assert count >= scale // (80 * ell**6)
        assert count >= scale // ell**15


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("exact cores, surviving square/mark screen", *cores())
    print("three-site arm triples", triples())
    print("synthetic rows, remote sites, ordered rows", *nested())
    capacities()
    print("loss ledgers 897")
    print("OK")
