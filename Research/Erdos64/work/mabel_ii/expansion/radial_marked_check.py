"""Exhaustive local table for radial_marked.md and radial_free_edges.md.

Positive masks give actual edge lengths. This finite reduction requires
only the three local templates in those proofs. No run searches graph orders.
"""
from collections import Counter
from itertools import combinations, permutations, product
import networkx as nx

T = Counter()
FORBIDDEN = {2, 6, 14, 30}
A = {"14", "145", "1456"}
B = {"34", "346"}
D = {"23"}
E = {"1256"}
ALLOWED = A | B | D | E | {"234"}


def prices(K, x, y, avoid=()):
    g = K.copy()
    g.remove_nodes_from(avoid)
    return frozenset(len(p) - 1 for p in nx.all_simple_paths(g, x, y))


def code(w):
    return "".join(map(str, sorted(w)))


def compatible(a, b):
    return all(x + y not in FORBIDDEN for x in a for y in b)


def local_rows(ignore_paths=False):
    for kind in ("pentagon", "theta", "chord"):
        g = nx.Graph()
        if kind == "pentagon":
            nx.add_cycle(g, range(5))
        else:
            nx.add_path(g, (0, 1, 2))
            nx.add_path(g, (0, 3, 4, 2))
            nx.add_path(g, (0, 5, 6, 2))
            if kind == "chord":
                g.add_edge(3, 5)
        # Choose all external triangular edges and for each either attach
        # a tip now or record which end is the seam center.
        for k in range(2 if kind == "chord" else 3):
            for tri in combinations(g.edges, k):
                if kind == "theta" and sum(1 for e in tri if 1 not in e) >= 2:
                    continue
                for roles in product((0, 1, 2), repeat=k):
                    K = g.copy()
                    seams = Counter()
                    outer = set()
                    for (a, b), role in zip(tri, roles):
                        if role == 0:
                            nx.add_path(K, (a, len(K), b))
                        else:
                            if role == 1:
                                a, b = b, a
                            seams[a] += 1
                            outer.add(b)
                    if len(outer) < sum(seams.values()) or set(seams) & outer:
                        continue
                    if any(len(C) in {4, 8} for C in nx.simple_cycles(K)):
                        continue
                    base = {v: K.degree(v) + (v in outer) for v in K}
                    if any(base[v] != 3 for v in outer):
                        continue
                    for mask in range(1 << len(K)):
                        S = {v for v in K if mask >> v & 1}
                        if not set(seams) <= S or S & outer:
                            continue
                        high = S | {v for v in K if base[v] >= 4}
                        if any(u in high and v in high for u, v in K.edges):
                            continue
                        M = {v for v in K if base[v] == 2 and v not in S}
                        if not ignore_paths and any(prices(K, u, v) & FORBIDDEN for u, v in combinations(M, 2)):
                            continue
                        R = {u: frozenset().union(*(prices(K, u, x) for x in M)) for u in S}
                        P = {frozenset((u, v)): prices(K, u, v) for u, v in combinations(S, 2)}
                        T[kind] += 1
                        yield K, S, M, seams, R, P


def clean_table():
    rows = [
        ("012340 051 263", "456", ["23456", "23456", "3456"]),
        ("012340 354", "025", ["234", "2345", "2345"]),
        ("012 0342 0562 35", "146", ["23456"] * 3),
        ("012 0342 0562 35", "046", ["23456"] * 3),
        ("012 0342 0562 35", "136", ["23456"] * 3),
    ]
    for paths, triple, wanted in rows:
        K = nx.Graph()
        for path in paths.split():
            nx.add_path(K, path)
        assert [code(prices(K, x, y)) for x, y in combinations(triple, 2)] == wanted
        assert all(set(K[x]) & set(triple) for x in set(K) - set(triple))
        T["clean_rows"] += 1


def main():
    clean_table()
    mixed, clean, turns, order3 = set(), set(), set(), set()
    for K, S, M, seams, R, P in local_rows():
        assert 1 <= len(S) <= 3 and len(K) <= 9
        for w in P.values():
            assert 2 <= min(w) <= 3
            assert all(y-x <= 2 for x, y in zip(sorted(w), sorted(w)[1:]))
            if max(w) < 2 * min(w):
                assert code(w) in {"23", "34"}
        for u, v in permutations(S, 2):
            a = frozenset().union(*(prices(K, u, x, {v}) for x in M))
            b = frozenset().union(*(prices(K, v, x, {u}) for x in M))
            turns.add((P[frozenset((u, v))], a, b))
        if len(S) == 3:
            for seq in permutations(S):
                order3.add(tuple(prices(K, x, y, S - {x, y}) for x, y in combinations(seq, 2)))
        seq = sorted(S)
        if not M:
            assert len(seq) == 3 and len(K) <= 7
            assert all(w == frozenset(range(min(w), max(w)+1)) and max(w) >= 2*min(w)
                       for w in P.values())
            assert sum(min(w) == 3 for w in P.values()) <= 1
            clean.add((tuple(seams[x] for x in seq),
                       tuple(P[frozenset(pair)] for pair in combinations(seq, 2))))
        else:
            info = tuple((R[x], seams[x]) for x in seq)
            mixed.update(info)
            codes = [code(a) for a, _ in info]
            if set(codes) <= ALLOWED:
                balance = sum(1 if x in A | D else -1 if x in B | E else 0 for x in codes)
                assert balance >= 1
                T["positive_balance"] += 1

    # Distinct pieces cannot share two or three active labels.
    for (p, a, b), (q, c, d) in product(turns, repeat=2):
        assert (any(x + y in (4, 8) for x, y in product(p, q))
                or not compatible(a, c) or not compatible(b, d))
    for s, t in product(order3, repeat=2):
        assert any(x + y in (4, 8) for p, q in zip(s, t) for x, y in product(p, q))

    masks = {a for a, flag in mixed}
    for a in masks:
        assert min(a) <= 3 <= max(a) <= 7
        assert all(y - x <= 4 for x, y in zip(sorted(a), sorted(a)[1:]))
    for (a, f), (b, h) in product(mixed, repeat=2):
        if compatible(a, b):
            assert ((code(a) in A and code(b) in B) or (code(a) in B and code(b) in A)
                    or (code(a) in D and code(b) in E) or (code(a) in E and code(b) in D))
        if code(a) in D:
            assert f > 0
        if code(a) in E:
            assert f == 0

    # A clean node has exactly three high labels. At an isolated one,
    # choose one incident marked piece at every label, ignoring its seams.
    isolated = set()
    for seams, costs in clean:
        for row in product(masks, repeat=3):
            if any(x+y+w in FORBIDDEN for (a, b), P in zip(combinations(row, 2), costs)
                   for x, y, w in product(a, b, P)):
                continue
            isolated.add(tuple(sorted((flag, code(a)) for flag, a in zip(seams, row))))
    assert isolated == {
        ((0, '23'), (0, '23'), (0, '34')),
        ((0, '34'), (0, '34'), (1, '34')),
        ((0, '234'), (0, '34'), (1, '34')),
        ((0, '23'), (0, '34'), (1, '34')),
        ((0, '34'), (0, '34'), (1, '23')),
        ((0, '34'), (0, '34'), (1, '234')),
    }
    # The only possible combined deficit below -2 would involve a
    # marked turn of prices {3,4} and another weak marked turn.
    for p, a, b in turns:
        if code(p) == '34':
            T["weak_34"] += 1
    incident = set()
    for K, S, M, seam, R, P in local_rows():
        for (x, y) in permutations(S, 2):
            w = P[frozenset((x, y))]
            incident.add((R[x], max(w) - 2*min(w)))
    for (a, i), (b, j) in product(incident, repeat=2):
        assert not compatible(a, b) or i + j >= -2
    T["ordered_triples"] = len(order3)
    T["ordered_turns"] = len(turns)
    T["approach_masks"] = len(masks)
    T["isolated_patterns"] = len(isolated)
    for name in ("pentagon", "theta", "chord"):
        T[name] //= 2  # local_rows ran twice
    for key in sorted(T):
        print(key, T[key])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    main()
