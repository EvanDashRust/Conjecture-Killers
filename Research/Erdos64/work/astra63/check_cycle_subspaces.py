"""Explicit trivalent gate controls; no dependencies outside standard library."""

from collections import Counter, deque
from itertools import combinations, permutations
from random import Random


def events(r):
    for j in range(1, r):
        for i in range(j - 1, -1, -1):
            yield (2 * i, 2 * j + 1)
        for i in range(j):
            yield (2 * i, 2 * j)


def wiring(r, gates):
    edges = []
    wires = [[] for _ in range(2 * r)]
    for j, (a, b) in enumerate(gates):
        assert a // 2 != b // 2
        u, v = 2 * j, 2 * j + 1
        wires[a].extend((u, v))
        wires[b].extend((v, u))
        edges.append((u, v, (1 << (a // 2)) ^ (1 << (b // 2))))
    for j in range(r):
        a, b = wires[2 * j : 2 * j + 2]
        assert a or b
        if a and b:
            edges.extend([(a[0], b[0], 1 << j), (a[-1], b[-1], 1 << j)])
            for w in (a, b):
                edges.extend((x, y, 1 << j) for x, y in zip(w[1::2], w[2::2]))
        else:
            w = a or b
            edges.extend((x, y, 1 << j) for x, y in zip(w[1::2], w[2::2] + [w[0]]))
    return edges


def graph(n, edges):
    adj = [set() for _ in range(n)]
    incident = [[] for _ in range(n)]
    for u, v, bit in edges:
        assert u != v and v not in adj[u] and bit
        adj[u].add(v)
        adj[v].add(u)
        incident[u].append(bit)
        incident[v].append(bit)
    for labels in incident:
        assert len(set(labels)) == 3 and labels[0] ^ labels[1] ^ labels[2] == 0
    return adj


def visit(adj, v, omit):
    stack = [v]
    reached = {v}
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in reached and w not in omit:
                reached.add(w)
                stack.append(w)
    return reached


def girth(adj):
    best = len(adj) + 1
    for root in range(len(adj)):
        queue = deque([root])
        d = {root: 0}
        parent = {root: None}
        while queue:
            u = queue.popleft()
            if 2 * d[u] >= best:
                continue
            for v in adj[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    parent[v] = u
                    queue.append(v)
                elif parent[u] != v:
                    best = min(best, d[u] + d[v] + 1)
    return best


def validate(r, sequence, plain):
    n = 2 * len(sequence)
    edges = wiring(r, sequence)
    adj = graph(n, edges)
    if plain and r <= 8:
        for cut in combinations(range(n), 2):
            root = next(i for i in range(n) if i not in cut)
            assert len(visit(adj, root, cut)) == n - 2
    lengths = Counter()
    masks = [0] * len(edges)
    for x in range(1, 1 << r):
        selected = {}
        for i, (u, v, label) in enumerate(edges):
            if (x & label).bit_count() % 2:
                selected.setdefault(u, set()).add(v)
                selected.setdefault(v, set()).add(u)
                masks[i] |= 1 << x
        assert all(len(links) == 2 for links in selected.values())
        assert len(visit(selected, next(iter(selected)), ())) == len(selected)
        lengths[len(selected)] += 1
        if plain:
            h = x.bit_count()
            assert len(selected) == 2 * h * (2 * r - h - 1)
        else:
            assert len(selected) % 6 == 0
    assert all(masks)
    # The lower degree test on this subspace is expressed in basis bits.
    # Every proper square-free monomial has even sum over all assignments.
    for m in range((1 << r) - 1):
        assert (1 << (r - m.bit_count())) % 2 == 0
    assert sum(lengths.values()) % 2 == 1
    if plain and r >= 4 and r % 2 == 0:
        assert all(l & (l - 1) for l in lengths)
    rng = Random(20261230 + r)
    for _ in range(50):
        cut = set(rng.sample(range(n), r // 3))
        lost = set(rng.sample(range(len(edges)), r // 4))
        excluded = 0
        for i, (u, v, _) in enumerate(edges):
            if i in lost or u in cut or v in cut:
                excluded |= masks[i]
        assert (1 << r) - excluded.bit_count() >= 1 << max(
            0, r - 2 * len(cut) - len(lost)
        )
    print(
        "plain" if plain else "small_buffer",
        "r",
        r,
        "order",
        n,
        "girth",
        girth(adj),
        "single_circuits",
        sum(lengths.values()),
        "distinct_lengths",
        len(lengths),
        "powers",
        sorted(l for l in lengths if not l & (l - 1)),
    )


def example():
    # Two bundles of four slots, period 2, six periods. Kept small to
    # exercise the identity routing. These are not the existence bounds.
    match = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
    for a, b in permutations(match, 2):
        for mask in range(16):
            states = list(range(4))
            for i, j in (a + b) * 6:
                if (mask >> i) & (mask >> j) & 1:
                    states[i], states[j] = states[j], states[i]
            assert states == list(range(4))
    previous = [None, None]
    todo = []

    def block(side, gates, other_start=None):
        # Keep the preceding layer and the next event away from repeated
        # paired slot labels at the interface.
        opts = [
            t
            for t in range(3)
            if t != previous[side]
            and t != other_start
            and (gates is None or gates not in match[t])
        ]
        start = opts[0]
        end = next(
            t
            for t in range(3)
            if t != start and (gates is None or gates not in match[t])
        )
        previous[side] = end
        for x, y in (match[start] + match[end]) * 6:
            todo.append((2 * x + side, 2 * y + side))
        return start

    first = block(0, None)
    block(1, None, first)
    for a, b in events(4):
        for _ in range(3):
            for side in sorted({a % 2, b % 2}):
                block(side, tuple(sorted([a // 2, b // 2])) if a % 2 == b % 2 else None)
            todo.append((a, b))
    block(0, None)
    block(1, None)
    if previous[0] == previous[1]:
        block(1, None)
    return todo


if __name__ == "__main__":
    for r in range(2, 13):
        validate(r, list(events(r)), True)
    validate(4, example(), False)
