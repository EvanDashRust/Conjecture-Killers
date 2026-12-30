"""Independent finite controls for power_rail_count.md, Python 3."""
from collections import Counter
from itertools import combinations, product


def lengths(edges, a, b, nx=4, ny=4):
    # Rails 0..nx-1 and nx..nx+ny-1, private open vertices on each rung.
    n = nx + ny + sum(p - 1 for i, j, p in edges)
    adj = [[] for _ in range(n)]

    def link(i, j):
        adj[i].append(j)
        adj[j].append(i)

    for i in range(nx - 1):
        link(i, i + 1)
    for i in range(nx, nx + ny - 1):
        link(i, i + 1)
    w = nx + ny
    for i, j, p in edges:
        for _ in range(p - 1):
            link(i, w)
            i = w
            w += 1
        link(i, j + nx)
    assert w == n
    seen = [False] * n
    ans = set()

    def visit(i, d):
        if i == b:
            ans.add(d)
            return
        seen[i] = True
        for j in adj[i]:
            if not seen[j]:
                visit(j, d + 1)
        seen[i] = False

    visit(a, 0)
    return ans


def run():
    counts = Counter()
    for js in product(range(4), repeat=4):
        for ps in product((1, 2, 3, 4), repeat=4):
            e = list(zip(range(4), js, ps))
            pairs = list(combinations(e, 2))
            col = False
            for (i, j, p), (x, y, r) in pairs:
                if abs(p - r) == x - i + abs(y - j):
                    col = True
                    if p != 3 and r != 3:
                        size = p + r + x - i + abs(y - j)
                        assert size in (4, 8)
                        counts["dyadic-collisions"] += 1
            if col:
                continue
            counts["admissible"] += 1
            counts["ties-present"] += len(set(js)) < 4
            # The last fixed rung g has price one, lambda_g = 9.
            b = lengths(e + [(4, 4, 1)], 0, 5, 5, 5)
            assert 9 in b
            signatures = set()
            monotone = set()
            f = None
            for i, j, p in e:
                base = i + j + p
                assert base in b
                if f is None or j >= f[1]:
                    f = (i, j, p)
                    assert base not in monotone
                    monotone.add(base)
                    continue
                x, y, r = f
                drop = i - x + y - j - r - p
                assert 9 - drop in b
                score = base + x + y + r - (9 - drop)
                assert score == 2 * (i + y) - 9 and score not in signatures
                signatures.add(score)
                counts["strict-scan"] += 1
            assert len(signatures) + len(monotone) == 4
            u = lengths(e, 0, 3)
            v = lengths(e, 0, 7)
            for (i, j, p), (x, y, r) in pairs:
                if y <= j:
                    a = i + p + j - y + r + 3 - x
                    d = x + r + 3 - y
                    assert a in u and d in v and d != i + p + 3 - j
                    assert a - d == i + j + p - 2 * x
                    counts["block-differences"] += 1
                if y < j:
                    dec = x - i + j - y - r - p
                    assert 9 - dec in b
                    counts["negative-exchanges"] += dec < 0
                    counts["neutral-exchanges"] += dec == 0
            for f in e:
                i, j, p = f
                for sign in (1, -1):
                    z = [(x, y) for x, y, r in e
                         if sign * (x - i) > 0 and sign * (j - y) > 0
                         and abs(x - i) + abs(y - j) == p + r]
                    assert all(c < d for (_, c), (_, d) in combinations(z, 2))
                    counts["neutral-pairs"] += len(z) * (len(z) - 1) // 2
            for (i, j, p), (x, y, r), (u0, v0, t) in combinations(e, 3):
                if j < y < v0:
                    changes = (p + r + y - j - x + i,
                               r + t + v0 - y - u0 + x,
                               p + t + v0 - j - u0 + i)
                    assert any(changes)
                    counts["ordered-triples"] += 1
    rho_inv, eta_inv = 10**14, 10**3
    assert rho_inv > 512 * eta_inv**3
    for key, n in sorted(counts.items()):
        print(key, n)


if __name__ == "__main__":
    run()
