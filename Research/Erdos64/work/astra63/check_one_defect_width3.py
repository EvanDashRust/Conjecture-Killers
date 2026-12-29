"""One interior bivalent at a width-three patch. Standard library, Python 3.10+.
Run with assertions enabled, together with check_weak_width3.py.
"""

from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from check_weak_width3 import (
    L,
    N,
    edgeok,
    order,
    cross,
    join,
    criteria,
    cycles,
    paths,
    canonical,
)

assert __debug__
assert not criteria({0: {32}})


# Generate ordinary children. The first 'start' faces are reserved.
def ordinary(start):
    slots = [(1, 2, 3), (0, 2, 3), (0, 1, 3)]

    def extend(ch, p, d, i, edges):
        if i == 3:
            yield ch, p, d, edges
            return
        yield from extend(ch, p, d, i + 1, edges)
        q = slots[i]
        for j in range(N):
            if any(
                a in q and not edgeok[order[(j, (q.index(a), 2, 1 - q.index(a)))]]
                for a, _ in edges
            ):
                continue
            if any(not cross(j, q, k, r) for k, r in zip(ch, p)):
                continue
            yield from extend(ch + [j], p + [q], d + L[j][1][2], i + 1, edges)

    for flags in product(range(2), repeat=3):
        edges = [(i, 3) for i, f in enumerate(flags) if f]
        yield from extend([], [], len(edges), start, edges)


def ext():
    for ch, p, d, edges in ordinary(1):
        if d == 0:
            continue
        E = join(ch, p, edges, 4)
        if not criteria(cycles(E)):
            continue
        yield d, E


def initial():
    for ch, p, d, edges in ordinary(0):
        if d != 2:
            continue
        E = join(ch, p, edges, 4)
        if not criteria(cycles(E)):
            continue
        yield d, E


def size(e):
    return max(3, 1 + max((max(f) for f in e), default=-1))


def safe_paths(e, a, b, avoid=-1):
    return paths(e, a, b, avoid) if any(a in f for f in e) else {}


def unorient(e):
    return min(canonical(e, p) for p in permutations(range(3)))


def flip(e):
    return [(x if x > 3 else (x - 1) % 4, y if y > 3 else (y - 1) % 4) for x, y in e]


def extensions():
    for _, _, e in L:
        yield False, tuple(e)
    for d, e in ext():
        yield True, tuple(flip(e))
    yield True, ()


def combine(h, p, j, star):
    # h is old red, with ports p, j is extension with 3 new vertex if star
    # vertices 0,1 remain ports, 2 forgotten in star, 3 new port
    n = max(3 + star, size(j))
    m = 3 if star else 2
    x = [0, 1, m]
    w = [x[p.index(a)] for a in range(3)] + list(range(n, n + size(h) - 3))
    g = [(w[a], w[b]) for a, b in h]
    v = [0, 1, 3, 2] + list(range(4, n)) if star else list(range(n))
    g.extend((v[a], v[b]) for a, b in j)
    assert all(a != b and max(a, b) >= 3 for a, b in g)
    assert len(set(tuple(sorted(f)) for f in g)) == len(g)
    return tuple(g)


def shifted(d, z):
    return {m << z: ks for m, ks in d.items()}


# For each outside path length t give the whole outside path one dummy
# edge bit. Any number of active slots contributes a common excess S
# to each linked cycle, of width at least S+2 when the bit is set.
def prices(C, P, high=12):
    if not P:
        return 0
    key = 1 << 255
    out = 0
    for t in range(1, high + 1):
        d = dict(C)
        for m, ks in P.items():
            k = {x + t for x in ks if x + t <= 31}
            if k:
                d[m | key] = k
        if not criteria(d):
            out |= 1 << t
    return out


class Record:
    def __init__(self, e, use_shift=False):
        assert len(e) < 120
        self.e = e
        self.d = tuple(sum(i in f for f in e) for i in range(3))
        self.C = cycles(e, 32)
        self.info = []
        self.P = []
        for i in range(3):
            a, b = sorted(set(range(3)) - {i})
            v = safe_paths(e, a, b)
            z = safe_paths(e, a, b, i)
            f = prices(self.C, v)
            g = f if v == z else prices(self.C, z)
            u = sum(1 << x for x in set().union(*v.values()))
            w = sum(1 << x for x in set().union(*z.values()))
            self.info.append((f, g, u, w))
            self.P.append((v, z))
        if use_shift:
            self.C = shifted(self.C, 128)
            self.P = [(shifted(v, 128), shifted(z, 128)) for v, z in self.P]

    def fits(self, p, ext):
        # p[i] of self corresponds to port i of ext. If the path on one
        # side may use the spare port, the path opposite must avoid it.
        for i, j in enumerate(p):
            f, g, u, w = self.info[j]
            F, G, U, W = ext.info[i]
            if f & W or g & U or F & w or G & u:
                return False
        return True

    def cross(self, p, ext):
        # Actual cycles crossing two patches. Internal template masks on
        # ext are shifted 128 bits, so identities cannot collide.
        C = defaultdict(set)
        for m, k in self.C.items():
            C[m].update(k)
        for m, k in ext.C.items():
            C[m].update(k)
        for i, j in enumerate(p):
            a, b = self.P[j]
            c, d = ext.P[i]
            pairs = [(a, d)]
            if a != b or c != d:
                pairs.append((b, c))
            for v, w in pairs:
                for m, M in v.items():
                    for n, N in w.items():
                        T = {x + y for x in M for y in N if x + y <= 50}
                        if T:
                            C[m | n].update(T)
        return criteria(C)


def roots():
    for flags in product(range(2), repeat=3):
        yield Record(
            tuple(f for c, f in zip(flags, combinations(range(3), 2)) if c), True
        )


def verify():
    F = [(star, Record(e, True)) for star, e in extensions()]
    end = list(roots())
    print("extensions", len(F), "root choices", len(end), flush=True)
    acc = defaultdict(set)
    for _, e in initial():
        acc[size(e) - 3].add(unorient(e))
    total = 0
    closure = Counter()
    for n in range(1, 31):
        H = acc.pop(n, set())
        if not H:
            continue
        cnt = Counter()
        for g in sorted(H):
            h = Record(g)
            assert size(g) == n + 3
            deg = sorted(sum(i in f for f in g) for i in range(3, n + 3))
            assert deg[0] == 2 and all(t >= 3 for t in deg[1:])
            assert all(max(f) >= 3 for f in g)
            # Retain any root degree on one boundary site and require >=3 on two.
            for j in end:
                if sorted(h.d[i] + j.d[i] for i in range(3))[1] < 3:
                    continue
                closure["checked"] += 1
                p = (0, 1, 2)
                if not h.fits(p, j):
                    continue
                closure["cross"] += 1
                if not h.cross(p, j):
                    continue
                closure["DFS"] += 1
                assert not criteria(cycles(g + j.e, 50)), (g, j.e)
            for p in permutations(range(3)):
                for star, j in F:
                    if star and h.d[p[2]] + j.d[2] < 3:
                        continue
                    if not h.fits(p, j):
                        continue
                    a = h.cross(p, j)
                    cnt[a] += 1
                    if not a:
                        continue
                    e = combine(g, p, j.e, star)
                    t2 = size(e) - 3
                    assert t2 > n
                    if a == 2 and not criteria(cycles(e, 50)):
                        continue
                    acc[t2].add(unorient(e))
        total += len(H)
        print(n, len(H), cnt[0], cnt[1], cnt[2], flush=True)
    assert not acc, list(acc)
    print("total graph types", total)
    print("roots", dict(closure))


if __name__ == "__main__":
    verify()
