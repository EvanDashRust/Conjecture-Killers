"""Independent width-four closure via labeled socket matchings and disjoint physical paths."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations
from pathlib import Path
import sys

from six_port_closure_audit import Part, bijection


MATCHINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
TARGET = (4, 8, 16, 32)


def paths(part, start, end, forbidden=0):
    if forbidden & ((1 << start) | (1 << end)):
        return
    def extend(u, seen, n):
        if u == end:
            yield n, seen
            return
        for v in part.adj[u]:
            bit = 1 << v
            if not (seen | forbidden) & bit:
                yield from extend(v, seen | bit, n + 1)
    yield from extend(start, 1 << start, 0)


@cache
def pair_menu(part, a, b):
    return sum(1 << k for k in {n for n, _ in paths(part, a, b)})


@cache
def double_menu(part, a, b, c, d):
    lengths = set()
    for n, occupied in paths(part, a, b):
        lengths.update(n + m for m, _ in paths(part, c, d, occupied))
    return sum(1 << k for k in lengths)


@cache
def incompatible(mask, joins):
    forbidden = 0
    for target in TARGET:
        for d in range(target - joins + 1):
            if mask & (1 << d):
                forbidden |= 1 << (target - joins - d)
    return forbidden


def is_clean(part):
    for u in range(part.n):
        for v in sorted(part.adj[u]):
            if u < v:
                part.adj[u].remove(v)
                part.adj[v].remove(u)
                cycle = any(n + 1 in TARGET for n, _ in paths(part, u, v))
                part.adj[u].add(v)
                part.adj[v].add(u)
                if cycle:
                    return False
    return True


@cache
def socket_subsets(part, size):
    tips = [i for i in range(part.n) for _ in range(part.cap[i])]
    return tuple(sorted(set(combinations(tips, size))))


def clean_join(a, b, links):
    if any(incompatible(pair_menu(a, u, v), 2) & pair_menu(b, x, y)
           for (u, x), (v, y) in combinations(links, 2)):
        return False
    if len(links) < 4:
        return True
    for i, first in enumerate(MATCHINGS):
        left = double_menu(a, *(links[j][0] for p in first for j in p))
        if not left:
            continue
        for j, second in enumerate(MATCHINGS):
            if i == j:
                continue
            right = double_menu(b, *(links[k][1] for p in second for k in p))
            if incompatible(left, 4) & right:
                return False
    return True


def physical_output(a, b, links):
    caps = list(a.cap + b.cap)
    edges = [(u, v) for u in range(a.n) for v in a.adj[u] if u < v]
    edges.extend((a.n + u, a.n + v) for u in range(b.n) for v in b.adj[u] if u < v)
    for u, v in links:
        caps[u] -= 1
        caps[a.n + v] -= 1
        edges.append((u, a.n + v))
    tips = [u for u in range(len(caps)) for _ in range(caps[u])]
    row = [len(tips), len(caps), len(edges), *tips, *(v for e in edges for v in e)]
    return Part(" ".join(map(str, row)))


def check(file):
    parts = [Part(s) for s in Path(file).read_text().splitlines()]
    by_key = defaultdict(list)
    for i, a in enumerate(parts):
        assert a.d <= 4 and all(3 <= sum(x) <= 4 for x in a.labels)
        assert all(min(sum(a.labels[u]), sum(a.labels[v])) <= 3 for u in range(a.n) for v in a.adj[u])
        assert is_clean(a)
        assert not any(bijection(a, parts[j]) is not None for j in by_key[a.key])
        by_key[a.key].append(i)
    seeds = {i for i, a in enumerate(parts) if a.n == 1}
    assert {parts[i].d for i in seeds} == {3, 4}
    tested = survivors = 0
    found = set(seeds)
    for i, a in enumerate(parts):
        for b in parts[:i + 1]:
            minimum = max(0, (a.d + b.d - 3) // 2)
            for q in range(minimum, min(a.d, b.d) + 1):
                for left in socket_subsets(a, q):
                    for right in socket_subsets(b, q):
                        candidates = {tuple(sorted(zip(left, perm))) for perm in permutations(right)}
                        for links in candidates:
                            if len(set(links)) != q:
                                continue
                            if any(min(sum(a.labels[u]), sum(b.labels[v])) > 3 for u, v in links):
                                continue
                            tested += 1
                            if not clean_join(a, b, links):
                                continue
                            survivors += 1
                            output = physical_output(a, b, links)
                            matches = [k for k in by_key[output.key] if bijection(output, parts[k]) is not None]
                            assert len(matches) == 1
                            found.add(matches[0])
    assert len(found) == len(parts)
    print("unordered model pairs", len(parts) * (len(parts) + 1) // 2)
    print("physical link assignments", tested, "clean outputs", survivors)
    print("verified models by boundary", sorted(Counter(p.d for p in parts).items()))


if __name__ == "__main__":
    check(sys.argv[1])
