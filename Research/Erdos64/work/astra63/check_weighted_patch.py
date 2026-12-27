"""Bounded controls for weighted_patch.md and return_charge.md.
Python 3.10+. No graph enumeration of proposed counterexamples.
"""
from itertools import combinations, product


def pieces(A):
    while A:
        bit = A & -A
        yield bit.bit_length() - 1
        A ^= bit


def charge_replay():
    # Hand-built graph with many overlapping ears of a common tree.
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (5, 6),
             (6, 3), (6, 7), (7, 0), (7, 2), (4, 7)]
    adj = [[] for _ in range(8)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))
    lengths = {}
    base = 15

    def grow(x, live, home, E):
        for y, i in adj[x]:
            if E >> i & 1:
                continue
            F = E | (1 << i)
            if home <= 4 and y <= 4 and not F & base:
                for j in pieces(F):
                    lengths[j] = min(lengths.get(j, 99), F.bit_count())
            if y not in live and (home > 4 or y > 4):
                grow(y, live | {y}, home, F)
    for a in range(5):
        grow(a, {a}, a, 0)
    assert len(lengths) == len(edges) - 4

    # Independent cycle enumeration from even sets of connected degree two.
    circles = []
    for mask in range(1, 1 << len(edges)):
        rows = [set() for _ in adj]
        for i in pieces(mask):
            a, b = edges[i]
            rows[a].add(b)
            rows[b].add(a)
        if any(len(r) not in (0, 2) for r in rows):
            continue
        pts = {i for i, r in enumerate(rows) if r}
        comp = {min(pts)}
        while (new := set().union(*(rows[x] for x in comp)) - comp):
            comp |= new
        if comp == pts:
            circles.append(mask)
    checks = 0
    tight = 0
    active = 0
    for vals in product((0, 1, 4, 6, 8), repeat=7):
        c = (0,)*4 + vals
        K = max(0, max(sum(c[j]-1 for j in pieces(C)) for C in circles))
        debit = sum(max(0, c[j]-K-lengths[j]) for j in lengths)
        assert debit <= 4
        active += int(debit > 0)
        tight = max(tight, debit)
        checks += 1
    print("overlapping-return cost vectors", checks, "circuits", len(circles),
          "positive debit", active, "largest debit", tight)


def weighted_splits():
    # A triangle of anchors with a diamond, two disjoint interiors sharing
    # their two exits, and a nonsymmetric two-contact star between 0 and 2.
    old = {0, 1, 2}
    edges = [(0, 3), (1, 4), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6),
             (1, 7), (7, 2), (1, 8), (8, 2), (0, 9), (9, 10), (9, 11),
             (10, 2), (11, 2)]
    adj = [set() for _ in range(12)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    K = 4
    checks = 0
    V = set(range(12))
    for mask in range(1, (1 << len(V)) - 1):
        U = set(pieces(mask))
        y = len(set().union(*(adj[v] for v in U))-U)
        for S in (U, V-U):
            assert len(S) <= (1+3*K)*(len(S & old)+y)
            checks += 1
    print("two-sided expansion tests", checks)


if __name__ == "__main__":
    charge_replay()
    weighted_splits()
