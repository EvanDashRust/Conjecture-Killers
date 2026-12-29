"""Independent replay of the four-high switched tests using subspace orbits."""

from collections import Counter
from itertools import combinations, permutations, product


def span(basis):
    s = {0}
    for v in basis:
        s |= {x ^ v for x in s}
    return frozenset(s)


def orbits():
    # Enumerate ordered-basis changes preserving the nonedge planes.
    planes = sorted({span(pair) for pair in combinations(range(1, 16), 2)}, key=sorted)
    assert len(planes) == 35
    disjoint = [
        t
        for t in combinations(planes, 4)
        if all(len(x & y) == 1 for x, y in combinations(t, 2))
    ]
    P = disjoint[0]
    # Four nonedge planes are unique up to change of basis.
    found = set()
    stabilizer = []
    for b in permutations(range(1, 16), 4):
        d = [0]
        for v in b:
            d.extend([z ^ v for z in d])
        if len(set(d)) < 16:
            continue
        result = tuple(frozenset(d[i] for i in plane) for plane in P)
        found.add(frozenset(result))
        if set(result) == set(P):
            stabilizer.append((d, tuple(result.index(p) for p in P)))
    assert len(found) == len(disjoint)
    # The missing nonzero points are a line-free cap only up to four.
    points = set(range(16)) - set().union(*P[:3])
    assert all(
        any((x ^ y) in s for x, y in combinations(s, 2))
        for s in combinations(points, 5)
    )
    left = set(product(*P))
    groups = []
    while left:
        q = min(left)
        orbit = {tuple(d[q[j]] for j in perm) for d, perm in stabilizer}
        assert orbit <= left
        left -= orbit
        groups.append((q, len(orbit)))
    print(
        "Plane quadruples",
        len(found),
        "stabilizer",
        len(stabilizer),
        "orbits",
        len(groups),
        flush=True,
    )
    return P, groups


def images(plane, k):
    # The supplied k is zero for rank two, otherwise the one
    # nonzero kernel vector of a rank-three block.
    a, b = (k, next(s for s in plane if s and s != k)) if k else sorted(plane)[1:3]
    c = next(i for i in range(1, 16) if i not in plane)
    d = next(i for i in range(1, 16) if i not in span((a, b, c)))
    X = [-1] * 16
    for i, j, l, m in product((0, 1), repeat=4):
        X[a * i ^ b * j ^ c * l ^ d * m] = (15 * j if k else 0) ^ (3 * l) ^ (5 * m)
    assert X.count(-1) == 0
    assert all((X[i] ^ X[j]) == X[i ^ j] for i, j in product(range(16), repeat=2))
    return X


def passing(labels, plane):
    # Require two edges at every direction in a prescribed subspace.
    return all(
        sum((v ^ k).bit_count() == 2 for v, k in zip(labels, p)) >= 2 for p in plane
    )


def lumps(X):
    # Two outside symbols suffice for this local test, plus all-missing.
    opts = []
    for j in range(4):
        masks = {(0xFFFF, True)}
        for v in range(64):
            if (not max(X[j]) > 7 and (v & 8)) or v.bit_count() % 2:
                continue
            m = sum(int((p ^ v).bit_count() != 2) << i for i, p in enumerate(X[j]))
            masks.add((m, v >= 48))
        opts.append(masks)
    for i in range(4):
        others = [j for j in range(4) if i != j]
        for x, large in opts[i]:
            if not large:
                continue
            for (a, _), (b, _) in product(opts[others[0]], opts[others[1]]):
                if a & b & x:
                    continue
                assert all(
                    z & ((a & b) | (a & x) | (b & x)) for z, _ in opts[others[2]]
                )


def add(v, w):
    return tuple(x ^ y for x, y in zip(v, w))


def orbit_counts(P, typ):
    out = Counter()
    X = [images(p, t) for p, t in zip(P, typ)]
    lumps(X)
    K = list(zip(*X))
    even = [
        [u for u in range(32) if u.bit_count() % 2 == 0 and (t != 0 or not u & 8)]
        for t in typ
    ]

    # Normalize by choosing a least representative modulo K.
    def norm(v, gauge=K):
        return min(add(v, w) for w in gauge)

    G = {norm(v) for v in product(*even) if passing(v, K)}
    out["good"] += len(G)
    allG = {add(v, w) for v, w in product(G, K)}
    for x, y in combinations(sorted(G), 2):
        if add(x, y) not in allG:
            continue
        z = norm(add(x, y))
        if z <= y:
            continue
        out["lines"] += 1
        for w in G:
            out["shifts"] += 1
            a = add(x, w)
            if add(a, y) not in allG or add(a, z) not in allG:
                continue
            assert any(all((v ^ s).bit_count() != 2 for v, s in zip(a, k)) for k in K)
    # Generate the three possible affine dimensions directly.
    seen = set()
    goods = sorted(G)
    for pos, x in enumerate(goods):
        for y in goods[pos:]:
            choices = [
                [p ^ q, (p ^ q) ^ 48] if p & q & 16 else [p ^ q] for p, q in zip(x, y)
            ]
            for v in product(*choices):
                out["sums"] += 1
                scores = [
                    sum((p ^ q).bit_count() == 2 for p, q in zip(v, w)) for w in K
                ]
                if min(scores) == 0:
                    continue
                out["weak"] += 1
                fail = [i for i, s in enumerate(scores) if s < 3]
                assert fail
                h = span(i ^ fail[0] for i in fail)
                assert len(h) >= 8
                if len(h) == 8:
                    H = tuple(K[i] for i in sorted(h))
                    a = norm(add(v, K[fail[0]]), H)
                    seen.add((H, a))
    out["hyperplanes"] = len(seen)

    # Each stored C is a hyperplane of K. Enumerate the candidate
    # vertex list from the good labels, then search by depth first walk.
    for H, a in seen:
        other = [k for k in K if k not in H]
        jump = add(a, other[0])
        assert all(
            sum((p ^ q).bit_count() == 2 for p, q in zip(a, k)) >= 3 for k in other
        )
        R = set()
        for v in G:
            choices = [
                [u, u ^ 48] if (w >> 4) == 3 and u & 16 else [u] for u, w in zip(v, a)
            ]
            for x in product(*choices):
                if passing(add(x, a), K):
                    R.add(norm(x, H))
                    R.add(norm(add(x, other[0]), H))
        out["vertices"] += len(R)
        adj = {v: set() for v in R}
        memo = {}
        for x, y in combinations(R, 2):
            w = add(x, y)
            if w not in memo:
                short = any(
                    sum((v ^ u).bit_count() for v, u in zip(w, k)) == 2 for k in H
                )
                memo[w] = short or (passing(w, K) and passing(add(w, a), other))
            if memo[w]:
                adj[x].add(y)
                adj[y].add(x)
                out["edges"] += 1
        unvisited = set(R)
        while unvisited:
            stack = [unvisited.pop()]
            active = set(stack)
            while stack:
                x = stack.pop()
                for y in adj[x] - active:
                    active.add(y)
                    stack.append(y)
            unvisited -= active
            assert all(norm(add(x, jump), H) not in active for x in active)
    return out


def main():
    planes, groups = orbits()
    total = Counter()
    for i, (typ, w) in enumerate(groups):
        local = orbit_counts(planes, typ)
        print(
            i + 1,
            "weight",
            w,
            "labels",
            local["good"],
            "cuts",
            local["hyperplanes"],
            flush=True,
        )
        total.update({k: w * v for k, v in local.items()})
    print(dict(total))


if __name__ == "__main__":
    main()
