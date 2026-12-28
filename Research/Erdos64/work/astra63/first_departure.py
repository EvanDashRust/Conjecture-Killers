"""Finite first-departure screen. See first_departure.md.

This is the final finite graph scan only. A supplied order limit is NOT
certified by the program. It never emits an unconditional proof verdict.
Use only Python's standard library, with assertions enabled for controls.
"""
from itertools import combinations


def ids(bits):
    while bits:
        b = bits & -bits
        yield b.bit_length() - 1
        bits ^= b


def neighbours(adj, bits):
    out = 0
    for i in ids(bits):
        out |= adj[i]
    return out & ~bits


def component(adj, bits):
    reach = bits & -bits
    while True:
        more = neighbours(adj, reach) & bits
        if not more:
            return reach
        reach |= more


def connected_after(adj, failures, V=None):
    """Connected after deleting up to failures. Nonempty order required."""
    V = (1 << len(adj)) - 1 if V is None else V
    if V.bit_count() < failures + 2:
        return False
    for r in range(failures + 1):
        for S in combinations(ids(V), r):
            T = V ^ sum(1 << i for i in S)
            if component(adj, T) != T:
                return False
    return True


def dyadic(x):
    return x >= 4 and not x & (x-1)


def menu(adj, s=0, t=1):
    stack = [(s, 1 << s)]
    out = set()
    while stack:
        x, mask = stack.pop()
        if x == t:
            out.add(mask.bit_count() - 1)
        else:
            stack.extend((v, mask | (1 << v)) for v in ids(adj[x] & ~mask))
    return frozenset(out)


def cycles(adj, V):
    """Vertex masks of simple cycles. Each starts at its smallest vertex."""
    for a in ids(V):
        options = V & ~((2 << a) - 1)
        stack = [(a, 1 << a)]
        while stack:
            x, mask = stack.pop()
            if mask.bit_count() >= 3 and adj[x] & (1 << a):
                yield mask
            stack.extend((v, mask | (1 << v))
                         for v in ids(adj[x] & options & ~mask))


def enlarged(adj, a, b):
    assert a != b and (adj[a] & (1 << b)) == 0
    out = list(adj)
    out[a] |= 1 << b
    out[b] |= 1 << a
    return tuple(out)


def edges(adj):
    return [(i, j) for i, row in enumerate(adj) for j in ids(row) if i < j]


def catalog_graphs(n):
    """All simple dyadic-free graphs with degree floor 2 and <=2 bivalents.

    For two bivalents the labels are fixed at 0,1 up to a permutation.
    One bivalent may be fixed at 0. Every newly created cycle uses the
    newly added edge, so its complement is an old simple path.
    """
    pairs = list(combinations(range(n), 2))
    for bivalents in range(min(2, n)+1):
        target = tuple(2 if i < bivalents else 3 for i in range(n))
        stack = [(0, (0,) * n)]
        while stack:
            j, adj = stack.pop()
            if j == len(pairs):
                if all(row.bit_count() >= k for row, k in zip(adj, target)):
                    yield adj, bivalents
                continue
            a, b = pairs[j]
            for add in (False, True):
                if add:
                    if any(i < bivalents and adj[i].bit_count() >= 2 for i in (a, b)):
                        continue
                    if any(dyadic(t+1) for t in menu(adj, a, b)):
                        continue
                    nxt = enlarged(adj, a, b)
                else:
                    nxt = adj
                if b == n-1 and nxt[a].bit_count() < target[a]:
                    continue
                stack.append((j+1, nxt))


def possible_openings(adj):
    """Superset of genuine rigid openings, retaining original anchor labels."""
    V = (1 << len(adj)) - 1
    if adj[0] & 2:
        return
    for A in range(3, V+1, 4):
        if A.bit_count() < 4:
            continue
        F = tuple((row & A) if A & (1 << i) else 0
                  for i, row in enumerate(adj))
        rest = V ^ A
        while rest:
            U = component(adj, rest)
            ends = neighbours(adj, U) & A
            if ends.bit_count() != 2:
                break
            x, y = ids(ends)
            if not F[x] & (1 << y):
                F = enlarged(F, x, y)
            rest ^= U
        else:
            if F[0] & 2 or F[0].bit_count() != 2 or F[1].bit_count() != 2:
                continue
            if connected_after(enlarged(F, 0, 1), 2, A):
                yield F, A


def small_separator(adj, V, U, H, threshold):
    """Vertex Menger, allowing deletion of both source and target sites."""
    for r in range(threshold + 1):
        for S in combinations(ids(V), r):
            rest = V ^ sum(1 << i for i in S)
            reached = U & rest
            while True:
                more = neighbours(adj, reached) & rest
                if not more:
                    break
                reached |= more
            if not reached & H:
                return True
    return False


def sparse_access(adj, V, delta):
    from math import isqrt
    high = sum(1 << i for i in ids(V) if adj[i].bit_count() > delta)
    rims = set(cycles(adj, V))
    m = max(map(int.bit_count, rims))
    return any(small_separator(adj, V, U, high, isqrt(m))
               for U in rims if U.bit_count() == m)


def passes_W(L):
    S = set(L)
    return any(all(x in S for x in range(l, 2*l + 4)) for l in S)


def passes_gap(L, R):
    seq = sorted(L)
    return all(y <= (1+R)*x for x, y in zip(seq, seq[1:]))


def classify(adj, L, R, delta):
    if not passes_W(L):
        return "singleton"
    if not passes_gap(L, R):
        return "gap"
    found = False
    for F, V in possible_openings(adj):
        found = True
        if not sparse_access(F, V, delta):
            return "linkage"
    return "no_departure" if found else "check_opening"


def unblocked_joins(key, prices, chain_keys):
    """Which two-outside-join costs lack a strict compatible replacement?

    chain_keys maps genuine menus to least (order, edge count) pairs.
    A missing representative leaves the corresponding case unresolved.
    """
    def measure(k, j):
        return k[0]+j, k[1]+j

    remaining = []
    for old in range(3):
        blocked = False
        for new in range(3):
            allowed = {x + old - new for x in prices}
            if any(measure(k, new) < measure(key, old) and S <= allowed
                   for S, k in chain_keys.items()):
                blocked = True
                break
        if not blocked:
            remaining.append(old)
    return remaining


def screen(limit, R, delta):
    """Brute-force scan with no hypothesis that limit is an adequate cutoff."""
    if limit < 1 or R < 1 or delta < 3:
        raise ValueError("positive limit and R, delta >= 3 required")
    chains, unresolved, todo = {}, [], []
    for n in range(1, limit+1):
        for adj, defects in catalog_graphs(n):
            if defects < 2:
                return {"status": "check_graph", "n": n, "edges": edges(adj)}
            if component(adj, (1 << n)-1).bit_count() != n:
                continue
            L = menu(adj)
            key = n, len(edges(adj))
            if L not in chains or key < chains[L]:
                chains[L] = key
            if not connected_after(adj, 1):
                continue
            if not any(dyadic(x+2) for x in L):
                cap = enlarged(enlarged(adj+(0,), 0, n), 1, n)
                return {"status": "check_graph", "n": n+1, "edges": edges(cap)}
            kind = classify(adj, L, R, delta)
            if kind != "no_departure":
                todo.append((key, adj, L, kind))
    # A change of the outside joins can even pay for a larger internal
    # representative. Use every catalogued order, conservatively retaining
    # cases which might need a chain beyond the supplied limit.
    for key, adj, L, kind in todo:
        joins = None if kind == "singleton" else unblocked_joins(key, L, chains)
        if joins is None or joins:
            unresolved.append({"test": kind, "order": key[0], "prices": sorted(L),
                               "edges": edges(adj), "possible_join_costs": joins})
    return {"status": "unresolved" if unresolved else "clear_through_limit_only",
            "through": limit, "R": R, "delta": delta, "rows": unresolved}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, required=True)
    parser.add_argument("--ratio", type=int, required=True)
    parser.add_argument("--degree", type=int, required=True)
    opts = parser.parse_args()
    print(json.dumps(screen(opts.through, opts.ratio, opts.degree), sort_keys=True))
