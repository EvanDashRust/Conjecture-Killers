"""Direct finite replay of the three-copy colored physical cycle construction."""

import collections
import itertools


def edge(u, v):
    return tuple(sorted((u, v)))


def child_shapes(shape, new):
    for item in sorted(shape):
        u, v = item
        branch = -new
        yield (shape - {item}) | {edge(u, branch), edge(v, branch), edge(new, branch)}


def colorings(shape):
    ns = collections.defaultdict(list)
    for u, v in shape:
        ns[u].append(v)
        ns[v].append(u)
    root = -1
    queue = [(root, v) for v in sorted(ns[root])]
    for u, v in queue:
        queue.extend((v, t) for t in sorted(ns[v]) if t != u)
    done = {}

    def visit(i):
        if i == len(queue):
            yield done.copy()
            return
        u, v = queue[i]
        used = {done[edge(u, t)] for t in ns[u] if edge(u, t) in done}
        for c in set(range(3)) - used:
            done[edge(u, v)] = c
            yield from visit(i + 1)
            del done[edge(u, v)]

    yield from visit(0)


def check_physical(shape, colors):
    ns = collections.defaultdict(list)

    def join(u, v):
        assert u != v and v not in ns[u]
        ns[u].append(v)
        ns[v].append(u)

    leaves = {u for e in shape for u in e if u >= 0}
    length = 2*len(leaves)
    for i, (u, v) in enumerate(sorted(shape)):
        for c in range(3):
            if c == colors[(u, v)]:
                continue
            weight = 1 + (7*i + (c+1)*(c+2) + len(shape)) % 6
            length += weight
            prev = (c, u)
            for step in range(1, weight):
                mid = ("sub", c, u, v, step)
                join(prev, mid)
                prev = mid
            join(prev, (c, v))
    for u in leaves:
        at = [c for c in range(3) if (c, u) in ns]
        assert len(at) == 2
        join((at[0], u), ("star", u))
        join((at[1], u), ("star", u))
    assert len(ns) == length and all(len(x) == 2 for x in ns.values())
    origin = next(iter(ns))
    prev, now = None, origin
    seen = set()
    while now not in seen:
        seen.add(now)
        later = next(v for v in ns[now] if v != prev)
        prev, now = now, later
    assert now == origin and len(seen) == length


shapes = [{edge(-1, v) for v in range(3)}]
for leaves in range(3, 7):
    count = 0
    for shape in shapes:
        for colors in colorings(shape):
            check_physical(shape, colors)
            count += 1
    print(f"{leaves} labels, {len(shapes)} topologies, {count} physical cycles checked")
    shapes = list(itertools.chain.from_iterable(child_shapes(g, leaves) for g in shapes))
