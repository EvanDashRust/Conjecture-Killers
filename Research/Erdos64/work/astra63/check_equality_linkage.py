"""Direct labelled controls for equality_linkage.md and dominant_linkage.md."""

from collections import Counter
from itertools import combinations, permutations


def graphs(n, floors, bivalent):
    """Square-free labelled graphs. Enforce floors and prescribed degree twos."""
    a = [set() for _ in range(n)]

    def rec(u):
        if u == n:
            yield a
            return
        first = max(0, floors[u] - len(a[u]))
        last = 2 - len(a[u]) if u in bivalent else n - u - 1
        for k in range(first, last + 1):
            for seq in combinations(range(u + 1, n), k):
                a[u].update(seq)
                for v in seq:
                    a[v].add(u)
                if all(len(a[x] & a[y]) < 2 for x, y in combinations(a[u], 2)):
                    yield from rec(u + 1)
                for v in seq:
                    a[v].remove(u)
                a[u].difference_update(seq)

    yield from rec(0)


def connected(a, omit):
    unseen = set(range(len(a))) - set(omit)
    stack = [unseen.pop()]
    while stack:
        new = a[stack.pop()] & unseen
        unseen -= new
        stack.extend(new)
    return not unseen


def dyadic_free_two_connected(a):
    if not all(connected(a, {v}) for v in range(len(a))):
        return False

    def octagon(p):
        if len(p) == 8:
            return p[0] in a[p[-1]]
        return any(octagon(p + (v,)) for v in a[p[-1]] if v > p[0] and v not in p)

    assert len(a) < 16
    return not any(octagon((u,)) for u in range(len(a) - 7))


def paths(a, u, v, avoid=frozenset()):
    def go(p):
        if p[-1] == v:
            yield p
        else:
            for x in a[p[-1]]:
                if x not in p and x not in avoid:
                    yield from go(p + (x,))

    yield from go((u,))


def costs(a, u, v, avoid=frozenset()):
    return {len(p) - 1 for p in paths(a, u, v, avoid)}


def test_equality(n):
    report = Counter()
    for a in graphs(n, [2] * 4 + [3] * (n - 4), {2, 3}):
        if not dyadic_free_two_connected(a):
            continue
        report["graphs"] += 1
        l = costs(a, 0, 1)
        d, p = min(l), max(l)
        assert p >= 2 * d - 2
        if p != 2 * d - 2:
            continue
        report["equal"] += 1
        totals = {
            len(left) + len(right) - 2
            for u, v in permutations((0, 1))
            for left in paths(a, 2, u)
            for right in paths(a, 3, v, set(left))
            if v not in left and 3 not in left
        }
        assert any(p <= t <= 12 * d for t in totals)
        if n == 6:
            assert totals == {3, 4}
    return report


def test_disjoint(n):
    """x,w,s labelled 0,1,2; the first region includes actual terminal arms."""
    report = Counter()
    for spare in (False, True):
        floors = [2, 2, 3] + [2] * int(spare) + [3] * (n - 3 - int(spare))
        for a in graphs(n, floors, {3} if spare else set()):
            if not dyadic_free_two_connected(a) or a[0] & {1, 2} or 2 in a[1]:
                continue
            # Test direct large-side arms, the first-pair condition and both
            # nontrivial surviving-side tests in E. Extra arm models are not used.
            l = a[2]
            if len(l) < 3 or not connected(a, {2}):
                continue
            core = set(range(n)) - {2}

            def touches(omit, goal, core=core, a=a):
                unseen = core - omit
                while unseen:
                    v = unseen.pop()
                    todo = [v]
                    hit = v in goal
                    while todo:
                        fresh = a[todo.pop()] & unseen
                        hit = hit or bool(fresh & goal)
                        unseen -= fresh
                        todo.extend(fresh)
                    if not hit:
                        return False
                return True

            if not all(touches({v}, goal) for v in core for goal in (l, {0, 1})):
                continue
            if any(
                not any(
                    i not in {u, v} and j not in {u, v} and costs(a, i, j, {2, u, v})
                    for i in l
                    for j in (0, 1)
                )
                for u, v in combinations(core, 2)
                if {u, v} != {0, 1}
            ):
                continue
            report["graphs"] += 1
            clean = [costs(a, 2, u, {1 - u}) for u in (0, 1)]
            z = sum(map(min, clean))
            U = [max(costs(a, 2, u)) for u in (0, 1)]
            phi = max(U) + min(map(max, clean)) - 2 * z
            psi = sum(U) - 2 * z
            assert phi >= -1 and psi >= 0
            report["min_phi"] = min(report.get("min_phi", phi), phi)
    return report


def aperture():
    total = 0
    for d in range(3, 65):
        D = 1 << 12
        l = D - d - 1
        p = 2 * d - 2
        assert l - 1 + d + 2 == D and 2 * l + 2 + p + 2 == 2 * D
        for t in range(p, 12 * d + 1):
            for r in {1, D + d - 1 - t, D + d - t}:
                assert (l + 2 + t + r <= 2 * D <= 2 * l + 3 + t + r) == (
                    2 * d - 1 <= t + r <= D + d - 1
                )
                total += 1
    print("aperture endpoint checks", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    aperture()
    for n in range(4, 9):
        print(
            n,
            "equality",
            dict(test_equality(n)),
            "first-region",
            dict(test_disjoint(n)),
        )
