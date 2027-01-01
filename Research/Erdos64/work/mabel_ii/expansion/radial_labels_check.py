"""Boundary-label variant of the finite marked control.

Every offered turn is an actual simple path. Row generation and the
unrestricted path masks are shared with radial_marked_check.
"""
from collections import Counter
from itertools import combinations, product
from radial_marked_check import local_rows, prices, FORBIDDEN, code

DYADIC = {2, 4, 8, 16, 32}
T = Counter()


def sumset(a, b):
    return frozenset(x + y for x in a for y in b)


def family_sum(classes):
    partial = {frozenset({0})}
    for family in classes:
        partial = {sumset(a, b) for a in partial for b in family}
    return partial


def boundary_rows(raw):
    for K, S, M, seam, arms, P in raw:
        for p in P.values():
            assert p & {2, 4}
            T["label_pair_tests"] += 1
        for x in S:
            if any(h + 1 in DYADIC for h in arms[x]):
                continue
            if any(prices(K, u, v, {x}) & FORBIDDEN for u, v in combinations(M, 2)):
                continue
            # Regardless of the tests at the label, the surviving row has
            # no two distinct marks at a prohibited distance in K.
            assert all(not prices(K, u, v) & FORBIDDEN for u, v in combinations(M, 2))
            assert len(S) == 3
            if M:
                assert code(arms[x]) == '245' and len(M) == 1 and len(K) == 7
                T["special_rows"] += 1
            yield (P, x)


def main():
    ordinary = list(local_rows())
    raw = list(local_rows(ignore_paths=True))
    T["raw_rows"] = len(raw)
    arms = {v for K, S, M, seam, R, P in ordinary if M for v in R.values()}
    menus = {p for K, S, M, seam, R, P in ordinary for p in P.values()}
    clean = {p for K, S, M, seam, R, P in ordinary if not M for p in P.values()}
    marked = {sumset(a, {1}) for a in arms}
    special = list(boundary_rows(raw))
    all_turns = {p for P, s in special for p in P.values()}
    activated = {p for P, s in special for edge, p in P.items() if s in edge}
    T["boundary_rows"] = len(special)
    T["activated_menus"] = len(activated)
    assert all(max(p) >= 2*min(p) for p in all_turns)
    for a, b in product(all_turns, menus):
        assert sumset(a, b) & {4, 8}
        T["overlap_tests"] += 1
    for length in range(7):
        for s in family_sum([activated] + [clean]*length + [menus]):
            assert s & DYADIC
            T["to_label"] += 1
        if length in (0, 2, 3, 6):
            for s in family_sum([activated] + [clean]*length + [marked]):
                assert s & DYADIC
                T["to_mark"] += 1
    # No isolated clean piece supports a boundary neighbor and two
    # marked attachments at its other labels.
    for K, S, M, seam, R, P in ordinary:
        if M:
            continue
        for x in S:
            for a in activated:
                options = []
                for y in S - {x}:
                    p = P[frozenset((x, y))]
                    options.append({b for b in marked if not sumset(sumset(a, p), b) & DYADIC})
                assert not all(options)
                T["one_clean"] += 1

    paid = 13 + 9*6
    total = paid*(1 + 7*110 + 9*11*(1 + 3*110))
    assert total == 2247180
    multiplier = 1 + 2*sum(x-1 for x in DYADIC)
    assert multiplier == 115
    assert total*(3 + multiplier**9) + 3 <= 3000000 * multiplier**9
    T["coefficient"] = 3000000 * multiplier**9
    for k in sorted(T):
        print(k, T[k])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use active assertions")
    main()
