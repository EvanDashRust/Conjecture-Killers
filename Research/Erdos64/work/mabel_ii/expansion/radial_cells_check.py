"""Finite local proof in radial_cells.md. Run with Python 3.12 and NetworkX.

The input bank below consists of adjacency-bit rows and marked port edges.
Exhaustive growth checks that every terminal cell is on the list, including
its port assignment. No truncation by graph order, radius or time is used.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import networkx as nx


def from_graph(g):
    return tuple(sum(1 << v for v in g[u]) for u in range(len(g)))


def to_graph(g):
    return nx.Graph([(u, v) for u, mask in enumerate(g) for v in range(u) if mask >> v & 1])


def theta():
    g = nx.Graph()
    for p in ((0, 1, 2, 3), (0, 4, 5, 3), (0, 6, 7, 3)):
        nx.add_path(g, p)
    return from_graph(g)


BANK = [
((14, 69, 131, 17, 40, 1104, 546, 260, 640, 2368, 2080, 1536), ((10, 11), (3, 4), (7, 8))),
((14, 69, 35, 273, 168, 532, 130, 80, 520, 288), ((6, 7), (8, 9))),
((14, 69, 131, 529, 40, 80, 1058, 2308, 640, 264, 2112, 1152), ((4, 5), (8, 9), (10, 11))),
((14, 133, 67, 529, 1064, 80, 36, 8450, 33408, 4360, 2064, 5120, 68096, 16512, 40960, 147712, 135168, 98304), ((13, 14), (10, 11), (5, 6), (16, 17))),
((50, 261, 522, 2068, 4105, 1089, 672, 320, 130, 8260, 2080, 1032, 8208, 4608), ((10, 11), (12, 13), (7, 8))),
((50, 4101, 2058, 148, 265, 1089, 672, 16456, 528, 320, 10272, 33796, 8194, 5120, 32896, 18432), ((8, 9), (12, 13), (14, 15))),
((50, 517, 8202, 4116, 265, 65, 160, 832, 1168, 32898, 2304, 5120, 67592, 147460, 40960, 16896, 135168, 73728), ((10, 11), (14, 15), (5, 6), (16, 17))),
((50, 5, 10, 532, 265, 65, 160, 4416, 2192, 1032, 2560, 9472, 8320, 6144), ((9, 10), (1, 2), (12, 13), (5, 6))),
((50, 261, 138, 1044, 521, 8257, 160, 68, 2562, 4368, 2056, 1280, 8704, 4128), ((6, 7), (10, 11), (12, 13))),
((50, 261, 138, 1044, 521, 2113, 160, 68, 514, 272, 2056, 1056), ((8, 9), (6, 7), (10, 11))),
((50, 261, 4106, 32788, 521, 2113, 160, 320, 16514, 132112, 2560, 1056, 270340, 20480, 8448, 589832, 163840, 66048, 528384, 294912), ((6, 7), (13, 14), (10, 11), (18, 19), (16, 17))),
(from_graph(nx.cycle_graph(6)), ((0, 1), (2, 3), (4, 5))),
(theta(), ((1, 2), (4, 5), (6, 7)))
]
T = Counter()


def bits(x):
    while x:
        y = x & -x
        yield y.bit_length() - 1
        x ^= y


@lru_cache(maxsize=50000)
def add(g, u, v):
    """Add an absent edge, rejecting it for a literal short dyadic."""
    assert g[u].bit_count() <= 2
    if v == len(g):
        g = g + (0,)
    else:
        assert g[v].bit_count() <= 2 and not g[u] >> v & 1
        # Old open path from u to v of length 3, 7 or 15.
        stack = [(u, 1 << u)]
        limit = 15 if len(g) >= 16 else 7 if len(g) >= 8 else 3
        while stack:
            x, seen = stack.pop()
            k = seen.bit_count()
            if k in (3, 7, 15) and g[x] >> v & 1:
                return None
            if k < limit:
                for z in bits(g[x] & ~(seen | (1 << v))):
                    stack.append((z, seen | (1 << z)))
    h = list(g)
    h[u] |= 1 << v
    h[v] |= 1 << u
    return tuple(h)


def next_choices(g, u, seen):
    mask = g[u] & ~seen
    if g[u].bit_count() < 3:
        mask |= sum(1 << i for i, row in enumerate(g)
                    if row.bit_count() < 3 and not seen >> i & 1)
        mask |= 1 << len(g)
    return mask


@lru_cache(maxsize=20000)
def extensions(g, x):
    """Added cycle through the missing edge at x. Record y in a joint exit."""
    assert g[x].bit_count() == 2

    def walk(h, path):
        d, u = len(path) - 1, path[-1]
        if d in (2, 4, 5) and g[x] >> u & 1:
            yield h, (u if not g[u] >> path[-2] & 1 else -1)
        if d == 5:
            return
        seen = sum(1 << v for v in path)
        targets = next_choices(h, u, seen)
        if d == 0:
            targets &= ~g[x]
        if d == 4:
            targets &= g[x]
        for v in bits(targets):
            w = h if h[u] >> v & 1 else add(h, u, v)
            if w:
                yield from walk(w, path + (v,))

    return tuple(sorted(set(walk(g, (x,)))))


def witnesses(g, h, x, y):
    """A second short cycle certifying that xy is not a true hinge."""
    a = next(bits(g[x] & ~(1 << y)))
    b = next(bits(g[y] & ~(1 << x)))
    p = next(bits(h[x] & ~g[x]))
    q = next(bits(h[y] & ~g[y]))

    def close(k, u, v, seen, d):
        if u == v:
            if d in (3, 5, 6):
                yield k
            return
        if d == 6:
            return
        targets = next_choices(k, u, seen)
        if d == 5:
            targets &= 1 << v
        for w in bits(targets):
            child = k if k[u] >> w & 1 else add(k, u, w)
            if child:
                yield from close(child, w, v, seen | (1 << w), d+1)

    out = set()
    for path in ((a, x, p), (b, y, q), (a, x, y, q), (p, x, y, b)):
        assert len(set(path[:-1])) == len(path) - 1
        mask = sum(1 << v for v in path[:-1])
        for child in close(h, path[0], path[-1], mask, len(path)-1):
            if child == h:
                return {h}
            out.add(child)
    return out


def branch(g, frozen, with_site=False):
    reserved = {u for edge in frozen for u in edge}
    waiting = {u for u in range(len(g)) if g[u].bit_count() == 2 and u not in reserved}
    if not waiting:
        return None
    neighbors = {u: set(bits(g[u])) & waiting for u in waiting}
    q = min(map(len, neighbors.values()))
    xs = sorted(u for u in waiting if len(neighbors[u]) == q)
    if q == 2:
        # Only a cycle seed, rotated to put an unmatched site first.
        assert len(waiting) == len(g)
        xs = xs[:1]
    best = None
    for x in xs:
        rows = set()
        if q == 1:
            y = next(iter(neighbors[x]))
            rows.add((g, frozen | {tuple(sorted((x, y)))}))
        for h, y in extensions(g, x):
            if y in reserved:
                continue
            for k in ([h] if y < 0 else witnesses(g, h, x, y)):
                if any(k[i].bit_count() != k[j].bit_count() for i, j in frozen):
                    continue
                remain = frozenset((i, j) for i, j in frozen if k[i].bit_count() == 2)
                rows.add((k, remain))
            # Discard only a candidate branching SITE already no better
            # than one whose entire legal list has been generated.
            if best is not None and len(rows) >= len(best):
                break
        if best is None or len(rows) < len(best):
            best = rows
            chosen = x
        if not best:
            break
    return (chosen, best) if with_site else best


def marked_graph(g, port_edges):
    graph = to_graph(g)
    for u, v in graph.edges:
        graph[u][v]["port"] = int(tuple(sorted((u, v))) in port_edges)
    return graph


def closure():
    match = nx.algorithms.isomorphism.categorical_edge_match("port", -1)
    reps = [marked_graph(g, f) for g, f in BANK]
    for a, b in combinations(reps, 2):
        assert not nx.is_isomorphic(a, b, edge_match=match)
    for (g, f), rep in zip(BANK, reps):
        assert g == from_graph(rep)
        assert all(rep.degree(v) == 2 + (v not in set(sum(f, ()))) for v in rep)
        assert all(len(c) not in (4, 8, 16) for c in nx.simple_cycles(rep))
    found = {11}  # the seed with all six sites already paired

    def visit(g, frozen, n):
        T[f"calls_{n}"] += 1
        T["max_order"] = max(T["max_order"], len(g))
        for root in range(n):
            seen = layer = 1 << root
            radius = 0
            while seen.bit_count() < len(g):
                block = 0
                for v in bits(layer):
                    block |= g[v]
                layer = block & ~seen
                assert layer
                seen |= layer
                radius += 1
            T["max_radius"] = max(T["max_radius"], radius)
        moves = branch(g, frozen)
        if moves is not None:
            for h, keep in moves:
                visit(h, keep, n)
            return
        T[f"terminals_{n}"] += 1
        current = marked_graph(g, frozen)
        choices = [i for i, rep in enumerate(reps) if len(g) == len(rep)
                   and nx.is_isomorphic(rep, current, edge_match=match)]
        assert len(choices) == 1, (g, frozen)
        found.add(choices[0])

    for n in (3, 5, 6):
        visit(from_graph(nx.cycle_graph(n)), frozenset(), n)
    assert found == set(range(len(BANK)))
    T["bank"] = len(found)
    add.cache_clear()
    extensions.cache_clear()


@lru_cache(None)
def matrix(i, left, right, shared=()):
    """Rows and columns are actual endpoint choices, each in port order."""
    g, _ = BANK[i]
    avoid = {x for pair in shared if pair not in (left, right) for x in pair}
    menus = []
    for x, y in product(left, right):
        graph = to_graph(g)
        graph.remove_nodes_from((set(left) | set(right) | avoid) - {x, y})
        menus.append(frozenset(len(p)-1 for p in nx.all_simple_paths(graph, x, y)))
    return tuple(menus)


def collision(P, Q, s):
    for i, p in enumerate(P):
        for j, q in enumerate(Q):
            cost = (i ^ j ^ s).bit_count()
            if any(a+b+cost in {2, 3, 4, 5, 6, 8, 16, 32} for a, b in product(p, q)):
                return True
    return False


def check_multiple(i, j):
    _, f = BANK[i]
    _, h = BANK[j]
    for k in range(2, min(len(f), len(h))+1):
        for F in combinations(f, k):
            for E in combinations(h, k):
                for R in permutations(E):
                    T["parallel_matchings"] += 1 << k
                    rules = []
                    for a, b in combinations(range(k), 2):
                        p = matrix(i, F[a], F[b], F)
                        q = matrix(j, R[a], R[b], E)
                        veto = tuple(collision(p, q, s) for s in range(4))
                        rules.append((a, b, veto))
                        if all(veto):
                            break
                    else:
                        for bits_ in product((0, 1), repeat=k):
                            assert any(veto[2*bits_[x]+bits_[y]] for x, y, veto in rules)


def compatibility():
    for i in range(len(BANK)):
        for j in range(i, len(BANK)):
            check_multiple(i, j)
    returns = {}
    for i, (g, f) in enumerate(BANK):
        for e in f:
            graph = to_graph(g)
            graph.remove_edge(*e)
            returns[i, e] = {len(p)-1 for p in nx.all_simple_paths(graph, *e)}
    blocked = set()
    for (i, e), first in returns.items():
        possible = set()
        for (j, _), second in returns.items():
            if not any(a+b in {4, 8, 16, 32} for a, b in product(first, second)):
                possible.add(j)
        if not possible:
            blocked.add(i)
            T["blocked_ports"] += 1
        if i < 11:
            assert possible <= {11, 12}
    assert blocked == {3, 4, 7, 8}
    for i in blocked:
        assert len(BANK[i][1]) <= 4
    T["blocked_cells"] = len(blocked)
    return blocked


def flip(P, s):
    return tuple(P[x ^ s] for x in range(4))


def transpose(P):
    return P[0], P[2], P[1], P[3]


def joint(P, Q):
    return tuple(frozenset(p + q + (i ^ j)
                           for i, j in product((0, 1), repeat=2)
                           for p in P[2*x+i] for q in Q[2*j+y])
                 for x, y in product((0, 1), repeat=2))


def profiles(P):
    return frozenset(frozenset(w + (i ^ s).bit_count()
                               for i in range(4) for w in P[i])
                     for s in range(4))


def sufficient(prices, slack):
    return any(all(h in prices for h in range(a, max(2*a+slack, a+3)+1))
               for a in prices)


def common(profiles_):
    result = None
    for selection in product(*profiles_):
        attainable = {0}
        for row in selection:
            attainable = {a+b for a, b in product(attainable, row)}
        result = attainable if result is None else result & attainable
    return result


def arithmetic(blocked):
    ordinary, pure = set(), set()
    for i, (g, f) in enumerate(BANK):
        if i in blocked:
            continue
        for e, d in permutations(f, 2):
            p = matrix(i, e, d)
            if i >= 11:
                pure.add(p)
            else:
                ordinary.add(p)
    menus = {profiles(p) for p in ordinary}
    T["adjustable_profiles"] = len(menus)
    for r in (2, 3):
        for chosen in combinations_with_replacement(menus, r):
            assert sufficient(common(chosen), r)
            T[f"groups_{r}"] += 1
    south = {flip(p, b) for p in pure for b in range(4)}
    for p in ordinary:
        assert any(all(sufficient(common([profiles(joint(t, q))]), -3)
                       for q in south) for t in (p, transpose(p)))
        T["one_adjustable"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    closure()
    arithmetic(compatibility())
    for k in sorted(T):
        print(k, T[k])
