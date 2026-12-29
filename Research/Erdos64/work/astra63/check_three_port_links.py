"""Replay grouped rows with an exposed triangle socket.

Python >= 3.10, without -O, in the same directory as check_mixed_links.py.
"""

from collections import Counter, defaultdict
from itertools import pairwise

from check_mixed_links import A, D, F, G, T, add, body, hit, patterns, safe, sig, strong

H = A
J = (2, 3, 4, 5)


def allowed(v):
    return strong(v) and not (sig(v) == 3 and v[0] % 2)


def rows():
    geometry = defaultdict(set)
    choices = Counter()
    self_links = 0
    for name, n, edges in patterns():
        g = body(n, edges)
        if g is None:
            continue
        free = sorted({x for f in g for x in f})
        for (x, y), v in g.items():
            geometry[v, 0].add((name, x // 5 == y // 5))
            assert allowed(v) == strong(v)
        # Mark any one suspended link as the used triangular socket.
        # No admissible passage needs two exposed endpoints.
        for i, (a, b, kind) in enumerate(edges):
            if kind == 0:
                continue
            sub = body(n, edges[:i] + edges[i + 1 :])
            assert sub is not None
            ret = {}
            for x in free:
                v = tuple(
                    sorted(
                        {price for y in (a, b) for price in sub[tuple(sorted((x, y)))]}
                    )
                )
                ret[x] = v
                geometry[v, 1].add((name, False))
                if a // 5 == b // 5 and a // 5 != x // 5:
                    assert name == "B" and hit(add(v, T))
                    self_links += 1
            if name == "L":
                assert ret == {1: H, 3: J, 4: J}
            else:
                assert sum(allowed(v) for v in ret.values()) >= 2
            choices[name, sum(allowed(v) for v in ret.values())] += 1
    print("Thin strong exits per exposed entrance", sorted(choices.items()))
    print("Self-link witnesses on looped B", self_links)
    for (v, mark), p in geometry.items():
        assert max(u - t for t, u in pairwise(v)) <= 7 and sig(v) >= -2
        if allowed(v):
            if v == F:
                assert not mark and p == {("L", True)}
            else:
                assert sig(v) >= 4 or (sig(v) == 3 and v[0] % 2 == 0)
        elif mark:
            assert p == {("B", False)} or p == {("L", False)}
    print(
        "Row counts by (mark, strong)",
        sorted(Counter((y, allowed(v)) for v, y in geometry).items()),
    )
    return geometry


def local(geometry):
    good = {(v, y) for (v, y) in geometry if allowed(v)}
    ordinary = {(A, 0), (D, 0)}
    misses = Counter()
    for u, i in good:
        for v, j in set(geometry) | ordinary:
            for x in range(i + j, 3):
                if hit(add(u, v, *([T] * x))):
                    continue
                assert i == 0 and all(same for _, same in geometry[u, 0])
                if (v, j) in ordinary:
                    misses["ordinary"] += 1
                elif not j:
                    assert geometry[u, i] == {("C", True)}
                    assert (
                        x == 0
                        and geometry[v, j] == {("B", False)}
                        and v == tuple(range(6, 12))
                    )
                    misses["B"] += 1
                elif x == 1:
                    assert u == G and v == H and geometry[v, j] == {("L", False)}
                    misses["H"] += 1
                else:
                    assert geometry[u, i] == {("C", True)}
                    assert geometry[v, j] == {("L", False)} and v in (H, J)
                    misses["L"] += 1
        for x in range(i, 3):
            if not hit(add(D, D, u, *([T] * x))):
                assert not i and geometry[u, i] == {("C", True)} and x <= 1
                misses["three sites"] += 1
        for v, j in good | {(A, 0)}:
            for x in range(i + j, 4):
                if not hit(add(D, D, u, v, *([T] * x))):
                    assert x == 3 and (u, v) == (F, A)
                    misses["four sites"] += 1
    print("Short missed cases", sorted(misses.items()))


def minimal(S):
    return {(v, y) for v, y in S if not any(set(u) < set(v) and x <= y for u, x in S)}


def verify(name, prefix, repeat, first, cap=None):
    states = {(0, (0,))}
    sizes = []
    for n in range(1, 30):
        rows, suspended = prefix[n - 1] if n <= len(prefix) else repeat
        nxt = set()
        for x, base in states:
            for v, lo in rows:
                for bit in range(lo, int(suspended) + 1):
                    used = x + bit if cap is not None else 0
                    if cap is not None and used > cap:
                        continue
                    row = add(base, v, T if bit else (0,))
                    if n < len(prefix) or not safe(row):
                        nxt.add((used, row))
        if n >= first:
            assert all(hit(row) for _, row in nxt)
        sizes.append(len(nxt))
        states = nxt
        if not states:
            break
    assert not states
    print(name, sizes)


def main():
    assert __debug__
    geometry = rows()
    local(geometry)
    S = minimal({(v, y) for v, y in geometry if allowed(v)})
    W = minimal(
        {r for r, p in geometry.items() if not allowed(r[0]) and ("L", False) not in p}
    )
    B = minimal(
        {
            r
            for r, p in geometry.items()
            if not allowed(r[0]) and any(k == "B" for k, b in p)
        }
    )
    AO = (A, 0)
    DO = (D, 0)
    O = S | {AO}
    M = O | W | {DO}
    for v, y in O:
        for charged in (v, add(v, T)):
            assert sig(charged) >= 0 and max(u - t for t, u in pairwise(charged)) <= 7
    verify("Strong plus arbitrary", [(S, True), (M, True)], (O, True), 3)
    verify(
        "Grouped non-HJ plus D with six direct A",
        [(S | W, True), ({DO}, False)] + [({AO}, False)] * 6,
        (O, True),
        8,
    )
    verify("Weak B with ordinary A", [(B, True)], ({AO}, True), 2)
    verify(
        "Two D plus strong, x at most three",
        [({DO}, False), ({DO}, True), (S, True)],
        (O, True),
        5,
        3,
    )
    print("All checks passed")


if __name__ == "__main__":
    main()
