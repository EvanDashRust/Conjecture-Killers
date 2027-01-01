"""Secondary audit of the 13-cell closure and the physical port prices.

The primary verifier supplies which site to branch on, and the bank.
We independently generate every selected list from immutable neighbor
sets. An edge refusal uses two disjoint half paths. Every terminal match
is checked by an explicit bijection search. No graph-order cutoff.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import radial_cells_check as primary

T = Counter()


def decode(raw):
    return tuple(frozenset(j for j in range(len(raw)) if mask & (1 << j)) for mask in raw)


def encode(g):
    return tuple(sum(1 << j for j in row) for row in g)


def tips(g, x, blocked, length):
    nodes = {x: [frozenset((x,))]}
    for _ in range(length):
        new = defaultdict(list)
        for last, sets in nodes.items():
            for nxt in g[last]:
                if nxt != blocked:
                    for sites in sets:
                        if nxt not in sites:
                            new[nxt].append(sites | {nxt})
        nodes = new
    return nodes


@lru_cache(50000)
def fresh_edge(g, x, y):
    if y == len(g):
        g += (frozenset(),)
    elif len(g[x]) == 3 or len(g[y]) == 3:
        return None
    else:
        for size in (4, 8, 16):
            if size > len(g):
                continue
            a = tips(g, x, y, size//2 - 1)
            b = tips(g, y, x, size//2)
            for v in a.keys() & b.keys():
                if any(u & w == {v} for u in a[v] for w in b[v]):
                    return None
    if len(g[x]) == 3:
        return None
    h = list(g)
    h[x] = g[x] | {y}
    h[y] = g[y] | {x}
    return tuple(h)


def routes(g, x, y, excluded, lengths, first_new):
    """List simple physical x,y routes, allowing arbitrary new sites."""
    if x == y:
        if 0 in lengths:
            yield g
        return
    stack = [(g, (x,))]
    while stack:
        h, path = stack.pop()
        u = path[-1]
        if len(path) in lengths:
            k = h if y in h[u] else fresh_edge(h, u, y)
            if k:
                yield k
        if len(path) >= max(lengths):
            continue
        choices = set(h[u])
        if len(h[u]) < 3:
            choices.update(i for i, N in enumerate(h) if len(N) < 3)
            choices.add(len(h))
        if len(path) == 1 and first_new:
            choices.difference_update(h[x])
        for v in choices:
            if v == y or v in excluded or v in path:
                continue
            k = h if v in h[u] else fresh_edge(h, u, v)
            if k:
                stack.append((k, path + (v,)))


def repair(g, x, y, h):
    # A short cycle witnessing a forbidden pairing at the proposed hinge.
    (a,) = g[x] - {y}
    (b,) = g[y] - {x}
    (p,) = h[x] - g[x]
    (q,) = h[y] - g[y]
    choices = set()
    for u, v, between in ((a, p, {x}), (b, q, {y}), (a, q, {x, y}), (p, b, {x, y})):
        lengths = tuple(k - 1 - len(between) for k in (3, 5, 6))
        for k in routes(h, u, v, between, lengths, False):
            if k == h:
                return {h}
            choices.add(k)
    return choices


@lru_cache(20000)
def covering(g, x):
    rows = set()
    for y in g[x]:
        for h in routes(g, x, y, set(), (2, 4, 5), True):
            assert len(h[x]) == 3
            if len(h[y]) == len(g[y]):
                rows.add((h, None))
            else:
                for k in repair(g, x, y, h):
                    rows.add((k, y))
    return rows


def children(g, frozen, x):
    old = {v for e in frozen for v in e}
    available = {v for v, N in enumerate(g) if len(N) == 2} - old
    assert x in available
    ylist = available & g[x]
    out = set()
    if len(ylist) == 2:
        assert len(available) == len(g)
    elif ylist:
        (y,) = ylist
        out.add((encode(g), frozen | {tuple(sorted((x, y)))}))
    for h, other in covering(g, x):
        if other in old:
            continue
        if all(len(h[x1]) == len(h[x2]) for x1, x2 in frozen):
            retained = frozenset((i, j) for i, j in frozen if len(h[i]) == 2)
            out.add((encode(h), retained))
    return out


BANK = [(decode(raw), f) for raw, f in primary.BANK]


def bijection(g, f, target):
    h, pairs = target
    if len(g) != len(h) or len(f) != len(pairs):
        return False
    order = []
    todo = set(range(len(g)))
    while todo:
        x = max(todo, key=lambda v: (len(g[v] - todo), len(g[v])))
        order.append(x)
        todo.remove(x)
    mapping = {}

    def rec(i):
        if i == len(g):
            return {tuple(sorted((mapping[x], mapping[y]))) for x, y in f} == set(pairs)
        x = order[i]
        group = [mapping[v] for v in g[x] if v in mapping]
        options = h[group[0]] if group else range(len(h))
        for y in options:
            if y in mapping.values() or len(h[y]) != len(g[x]):
                continue
            if not all((v in g[x]) == (w in h[y]) for v, w in mapping.items()):
                continue
            mapping[x] = y
            if rec(i+1):
                return True
            del mapping[x]
        return False

    return rec(0)


def inspect(raw, pairs, seed):
    g = decode(raw)
    assert encode(g) == raw and all(len(N) in (2, 3) for N in g)
    for x in range(seed):
        sites = {x}
        for _ in range(7):
            sites |= set().union(*(g[v] for v in sites))
        assert len(sites) == len(g)
    result = primary.branch(raw, pairs, with_site=True)
    if result is None:
        assert {v for e in pairs for v in e} == {v for v, row in enumerate(g) if len(row) == 2}
        assert any(bijection(g, pairs, item) for item in BANK)
        T["terminal_bijections"] += 1
        return
    x, rows = result
    ours = children(g, pairs, x)
    assert ours == rows, (raw, pairs, x, ours - rows, rows - ours)
    T["completed_lists"] += 1
    for h, f in ours:
        T["children"] += 1
        inspect(h, f, seed)


def matrix_entries(i, left, right, others):
    g, _ = BANK[i]
    blocked = frozenset(v for pair in others if pair not in (left, right) for v in pair)
    sets = []
    for x, y in product(left, right):
        todo = [(x, frozenset({x}))]
        unavailable = blocked | (set(left) | set(right)) - {x, y}
        costs = set()
        while todo:
            last, used = todo.pop()
            for z in g[last] - used - unavailable:
                if z == y:
                    costs.add(len(used))
                else:
                    todo.append((z, used | {z}))
        sets.append(frozenset(costs))
    return tuple(sets)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    for n in (3, 5, 6):
        g = tuple(frozenset({(v-1) % n, (v+1) % n}) for v in range(n))
        inspect(encode(g), frozenset(), n)
    for i, (g, f) in enumerate(BANK):
        for left, right in product(f, repeat=2):
            if left == right:
                continue
            rest = [p for p in f if p not in {left, right}]
            for k in range(len(rest)+1):
                for other in combinations(rest, k):
                    assert matrix_entries(i, left, right, other) == primary.matrix(i, left, right, other)
                    T["matrices"] += 1
    for key in sorted(T):
        print(key, T[key])
