"""Independent finite width-three verification for bare or [l,2l+1] prices.
Python 3.10+ standard library. Run with assertions enabled.
"""

assert __debug__
from itertools import permutations, combinations, product
from collections import defaultdict, Counter
from functools import lru_cache

# Adjacency masks. Vertices 0,1,2 are the boundary.
catalog = [
    (8, 8, 8, 7),
    (8, 16, 24, 21, 14),
    (8, 16, 32, 49, 42, 28),
    (72, 80, 96, 49, 42, 28, 7),
    (96, 40, 80, 50, 76, 11, 21),
    (8, 80, 160, 49, 74, 140, 146, 100),
    (160, 192, 16, 112, 140, 73, 42, 19),
    (192, 144, 32, 112, 138, 76, 41, 19),
    (128, 256, 96, 176, 328, 140, 276, 41, 82),
    (256, 160, 64, 400, 328, 194, 52, 42, 25),
    (288, 64, 128, 336, 392, 193, 42, 52, 25),
    (128, 256, 512, 416, 704, 328, 560, 25, 42, 84),
    (128, 256, 512, 896, 224, 336, 560, 25, 42, 76),
    (
        20480,
        10240,
        1536,
        2688,
        5376,
        16704,
        8352,
        8264,
        16432,
        2060,
        4116,
        522,
        1041,
        194,
        289,
    ),
    (
        32768,
        20480,
        10240,
        50176,
        41472,
        2240,
        4384,
        2592,
        5184,
        8336,
        16648,
        164,
        322,
        532,
        1034,
        25,
    ),
    (
        36864,
        16384,
        10240,
        49280,
        6400,
        17920,
        8960,
        33800,
        8272,
        1120,
        672,
        4116,
        2065,
        324,
        42,
        137,
    ),
    (
        16384,
        73728,
        32768,
        24592,
        8232,
        65808,
        17536,
        33856,
        69664,
        38912,
        2240,
        5632,
        2816,
        26,
        73,
        644,
        290,
    ),
    (
        98304,
        16384,
        8192,
        41088,
        82176,
        12800,
        19456,
        36872,
        67600,
        5152,
        2624,
        1344,
        672,
        44,
        82,
        137,
        273,
    ),
    (
        32768,
        131072,
        65536,
        33312,
        33856,
        66056,
        132112,
        151552,
        75776,
        8232,
        16464,
        12544,
        18560,
        2816,
        5248,
        25,
        292,
        194,
    ),
]


def prep(E):
    g = defaultdict(set)
    for a, b in E:
        g[a].add(b)
        g[b].add(a)
    v = {}
    for i, (a, b) in enumerate(E):
        v[a, b] = v[b, a] = 0 if g[a] & g[b] else (1 << i)
    return dict(g), v


def paths(E, a, b, avoid=-1):
    g, v = prep(E)
    d = defaultdict(set)

    def go(x, seen, mask):
        if x == b:
            d[mask].add(len(seen) - 1)
        else:
            for y in g[x] - seen - {avoid}:
                go(y, seen | {y}, mask | v[x, y])

    go(a, {a}, 0)
    return d


# Refine boundary-singleton partition, individualize recursively at ties.
def canonical(E, p=(0, 1, 2)):
    g, v = prep(E)
    n = 1 + max(max(g), 2)
    for i in range(3):
        g.setdefault(i, set())

    def rec(P):
        while True:
            B = {x: i for i, S in enumerate(P) for x in S}
            split = []
            for S in P:
                d = defaultdict(list)
                for x in S:
                    d[tuple(sorted(B[y] for y in g[x]))].append(x)
                split.extend(d[k] for k in sorted(d))
            if len(P) == len(split):
                break
            P = split
        for i, S in enumerate(P):
            if len(S) > 1:
                return min(
                    rec(P[:i] + [[x], [y for y in S if y != x]] + P[i + 1 :]) for x in S
                )
        return tuple(sorted(tuple(sorted((B[x], B[y]))) for x, y in E))

    return rec([[v] for v in p] + [range(3, n)])


def registrations():
    Q = {}
    for i, t in enumerate(catalog):
        assert 4 <= len(t) <= 18
        for a, w in enumerate(t):
            assert not (w >> len(t)) and not ((w >> a) & 1)
            if a < 3:
                assert w.bit_count() in (1, 2) and not w & 7
            else:
                assert w.bit_count() == 3
            for b, u in enumerate(t):
                assert ((w >> b) & 1) == ((u >> a) & 1)
        g = [
            (a, b)
            for a, w in enumerate(t)
            for b in range(a + 1, len(t))
            if (w >> b) & 1
        ]
        for p in permutations(range(3)):
            h = canonical(g, p)
            assert h not in Q or Q[h][0] == i
            Q[h] = (i, tuple(sum(a in e for e in h) for a in range(3)), h)
    return Q


Q = registrations()
L = list(Q.values())
N = len(L)
ind = {e: i for i, (j, d, e) in enumerate(L)}
order = {
    (i, p): ind[canonical(e, p)]
    for i, (j, d, e) in enumerate(L)
    for p in permutations(range(3))
}
print("catalog size", N)


class Square(Exception):
    pass


def cycles(E, cap=16):
    g, V = prep(E)
    D = defaultdict(set)
    for a in g:

        def go(b, x, seen, m):
            if x > b and a in g[x]:
                k = len(seen)
                if k == 4:
                    raise Square
                D[m | V[x, a]].add(k)
            if len(seen) < cap:
                for y in g[x] - seen:
                    if y > a:
                        go(b, y, seen | {y}, m | V[x, y])

        try:
            for b in g[a]:
                if b > a:
                    go(b, b, {a, b}, V[a, b])
        except Square:
            return {0: {4}}
    return D


@lru_cache(None)
def compatible(a, ks):
    if min(ks) < 3 + 2 * a:
        return False
    if max(ks) // 2 + 1 + a < min(ks):
        return True
    for s in range(a, max(ks) + 1):
        if all((1 << ((s + k // 2 + a).bit_length())) <= s + k - 1 for k in ks):
            return True
    return False


def criteria(D):
    # 0 is an exclusion, 1 is bare feasible, 2 is unresolved.
    req = [m for m, ks in D.items() if any(k >= 4 and not k & (k - 1) for k in ks)]
    if not req:
        return 1
    if not all(req):
        return 0

    def dfs(A, B):
        # A is compulsory active, B compulsory bare.
        choices = None
        for m in req:
            if m & A:
                continue
            c = m & ~B
            if not c:
                return 0
            if choices is None or c.bit_count() < choices.bit_count():
                choices = c
        old = {}
        for m, ks in D.items():
            if not (r := A & m):
                continue
            if r in old:
                v, a, b = old[r]
                v = v | ks
                a |= m
                b &= m
            else:
                v, a, b = ks, m, m
            if not compatible(r.bit_count(), tuple(sorted(v))):
                # A completion must split these equal active subsets.
                c = (a ^ b) & ~B
                if not c:
                    return 0
                if choices is None or c.bit_count() < choices.bit_count():
                    choices = c
            old[r] = v, a, b
        if choices is None:
            return 2
        while choices:
            b = choices & -choices
            if t := dfs(A | b, B):
                return t
            B |= b
            choices ^= b
        return 0

    return dfs(0, 0)


def join(ch, slots, E, r):
    E = list(E)
    n = r
    for i, p in zip(ch, slots):
        g = L[i][2]
        k = 1 + max(max(f) for f in g)
        pt = tuple(p) + tuple(range(n, n + k - 3))
        E.extend((pt[a], pt[b]) for a, b in g)
        n += k - 3
    return E


P = [paths(E, 0, 1) for _, k, E in L]
C = [cycles(E) for _, k, E in L]
for i in range(N):
    assert criteria(C[i]) == 1
P0 = [paths(E, 0, 1, avoid=2) for _, k, E in L]
assert all(len(E) < 40 for _, k, E in L)


def pair(i, j, parallel=False):
    # Shared ports 0 and 1. If the third ports coincide too, insist that
    # the second path avoids that common port. Only a necessary test.
    d = defaultdict(set)
    for a, M in C[i].items():
        d[a].update(M)
    for b, T in C[j].items():
        d[b << 40].update(T)
    for a, M in P[i].items():
        for b, T in (P0[j] if parallel else P[j]).items():
            Z = {x + y for x in M for y in T if x + y <= 24}
            if 4 in Z:
                return 0
            if Z:
                d[a | (b << 40)].update(Z)
    return criteria(d)


def cross(i, p, j, q):
    a, b = sorted(set(p) & set(q))
    return ok[order[(i, (p.index(a), p.index(b), 3 - p.index(a) - p.index(b)))]][
        order[(j, (q.index(a), q.index(b), 3 - q.index(a) - q.index(b)))]
    ]


ok = [[0] * N for _ in range(N)]
cx = Counter()
for i in range(N):
    for j in range(i + 1):
        k = pair(i, j)
        cx[k] += 1
        ok[i][j] = ok[j][i] = k
print("pair", cx)
edgeok = []
for i, (_, _, e) in enumerate(L):
    edgeok.append(criteria(cycles(tuple(e) + ((0, 1),))))
print("edge", Counter(edgeok))


def maincheck():
    used = set()
    for mm in range(5):
        counts = Counter()
        survivor = Counter()

        def test(ch, slots, edges, r):
            E = join(ch, slots, edges, r)
            s = criteria(cycles(E))
            counts[s] += 1
            if s == 1:
                h = canonical(E)
                assert h in ind, (E, h)
                survivor[L[ind[h]][0]] += 1
                used.add(L[ind[h]][0])
            assert s < 2, (mm, ch, edges)

        if mm == 0:
            for i in range(N):
                for j in range(i + 1):
                    if not all(
                        pair(order[i, p], order[j, p], True)
                        for p in ((0, 1, 2), (0, 2, 1), (1, 2, 0))
                    ):
                        counts["prefilter"] += 1
                        continue
                    test([i, j], [(0, 1, 2)] * 2, [], 3)
        else:
            active = mm - 1
            slots = [(1, 2, 3), (0, 2, 3), (0, 1, 3)][:active]
            for flags in product(range(2), repeat=3):
                edges = [(i, 3) for i, f in enumerate(flags) if f]

                def extend(ch, d):
                    i = len(ch)
                    if i == active:
                        if d >= 3:
                            test(ch, slots, edges, 4)
                        return
                    p = slots[i]
                    for j in range(N):
                        if any(
                            a in p
                            and not edgeok[order[(j, (p.index(a), 2, 1 - p.index(a)))]]
                            for a, _ in edges
                        ):
                            continue
                        if any(not cross(j, p, k, q) for k, q in zip(ch, slots)):
                            continue
                        extend(ch + [j], d + L[j][1][2])

                extend([], len(edges))
        print("production", "parallel" if not mm else str(active) + " children", counts)
    assert used == set(range(len(catalog)))
    print("all graph types witnessed", len(used))


if __name__ == "__main__":
    maincheck()
    total = 0
    for i, (_, d, e) in enumerate(L):
        for f, g in product(range(2), repeat=2):
            if d[2] + f + g < 3:
                continue
            E = [(0, 2)] * f + [(1, 2)] * g
            assert not criteria(cycles(list(e) + E))
            total += 1
    print("two-terminal exclusions", total)
