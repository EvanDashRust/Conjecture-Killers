"""Finite geometry tests. No existence of a narrow family is assumed."""
from itertools import combinations, product
from math import gcd
from random import Random


def partitions():
    rows = [
        ("1234", "12", "1245", "1235"),
        ("24", "23", "2345", "25"),
    ]
    rails = ["12345", "13452"]
    expected = [{(0, 2), (1, 3)}, {(0, 3), (1, 2)}]
    for row, pair in zip(rows, expected):
        signed = [0]*13
        for s, sign in zip(row, (1, -1, 1, -1)):
            adj = {j: [] for j in range(4)}
            for rail in (0, 1):
                for x in rails[rail]:
                    adj[rail, x] = []

            def add(x, y):
                adj[x].append(y)
                adj[y].append(x)

            for rail, order in enumerate(rails):
                add(2*rail, (rail, order[0]))
                add(2*rail+1, (rail, order[-1]))
                for i in range(4):
                    if sum(y in s for y in order[:i+1]) % 2 == 0:
                        add((rail, order[i]), (rail, order[i+1]))
                        signed[rail*4+i] += sign
            for y in s:
                add((0, y), (1, y))
                signed[7+int(y)] += sign
            seen = set()
            ends = set()
            for start in range(4):
                if start in seen:
                    continue
                t = start
                while True:
                    assert t not in seen
                    seen.add(t)
                    following = [v for v in adj[t] if v not in seen]
                    if not following:
                        break
                    assert len(following) == 1
                    t = following[0]
                ends.add((start, t))
            assert seen == {x for x in adj if adj[x]}
            assert ends == pair
        assert signed == [0]*11 + [2, 0]
    print("two endpoint pairings and eight full layouts")


def plateau_control():
    # Generate the avoidance class by deleting its largest value.
    active = [()]
    count = 0
    for n in range(1, 10):
        keep = []
        for p in active:
            for k in range(n):
                a = p[:k]+(n,)+p[k:]
                before, after = a[:k], a[k+1:]
                # Avoid 2341 and 4123. Only the new maximum can create one.
                if any(u<v and w<u for u,v in combinations(before, 2)
                       for w in after):
                    continue
                if any(x<y<z for x,y,z in combinations(after, 3)):
                    continue
                blocks = []
                high = 0
                for x in a:
                    if x > high:
                        blocks.append([])
                        high = x
                    else:
                        blocks[-1].append(x)
                spans = [(min(b), max(b)) for b in blocks if b]
                assert all(sum(u<=j<=v for u,v in spans) <= 2
                           for j in a)
                assert all(not (x<y<z) for b in blocks
                           for x,y,z in combinations(b, 3))
                count += 1
                keep.append(a)
        active = keep
    print("tail permutations in two-pattern avoidance class", count)


def sweep_control():
    rng = Random(64)
    turns = 0
    for _ in range(2000):
        n = 24
        gaps = [[rng.randrange(1, 80) for _ in range(n)] for _ in range(2)]
        sums = [[sum(g[:j]) for j in range(n+1)] for g in gaps]
        p, i, j, q = sorted(rng.sample(range(1,n), 4))
        trace = [(0, i)]
        total = 0

        def visit(r, t):
            nonlocal total
            u, v = trace[-1]
            if r != u:
                assert t == v
                total += 1
            else:
                assert abs(t-v) == 1
                total += gaps[r][min(t,v)]
            trace.append((r,t))

        for h in range(i-1, p-1, -1):
            visit(0, h)
        visit(1, p)
        gains = 0
        k = p
        while k < q:
            if i<k and k+1<j and not rng.randrange(2):
                h = rng.randrange(k+1,j)
                visit(0, k)
                for t in range(k+1,h+1):
                    visit(0, t)
                visit(1, h)
                gains += 2+sums[0][h]-sums[0][k]-(sums[1][h]-sums[1][k])
                k = h
            k += 1
            visit(1, k)
        visit(0, q)
        for t in range(q-1, j-1, -1):
            visit(0, t)
        assert len(trace) == len(set(trace))
        assert total == (2+sums[0][i]-sums[0][j]+gains+
                         sum(s[q]-s[p] for s in sums))
        turns += 1
    print("two-turn sweeps with individual real track gaps", turns)


def tripod_control():
    # Which sign is lost if contact 4 slides in its footprint?
    for order in ("12345", "13452"):
        for p, q, r, s in (("1234", "12", "1245", "1235"),
                           ("24", "23", "2345", "25")):
            signs = {sum(x in row for x in order[:order.index("4")]) % 2
                     for row in (p, r)}
            assert signs == {0, 1}
            straight = q if order == "12345" else s
            assert "4" not in straight
            assert sum(x in straight for x in order[:order.index("4")]) % 2 == 0
    cases = 0
    for x, y, z, gap in product(range(1, 26), repeat=4):
        if min(x, y, z) != 1:
            continue
        p, q, r = x+y, x+z, y+z
        assert gcd(2*p, q-p+gap, q-p-gap, r-gap) in (1, 2)
        if y == 1:
            assert (y+z-gap) - (z-y-gap) == 2
        cases += 1
    print("signed tripod roles and self-intersection arithmetic", cases)


if __name__ == "__main__":
    assert __debug__
    partitions()
    plateau_control()
    sweep_control()
    tripod_control()
