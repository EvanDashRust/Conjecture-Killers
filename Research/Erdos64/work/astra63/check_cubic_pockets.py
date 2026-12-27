"""Small exact controls for the finite parts of the cubic-pocket transfer.
No enumeration of counterexample orders. Use: python -B check_cubic_pockets.py
"""
from itertools import combinations
from collections import deque

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def sites(x):
    while x:
        v = x & -x
        yield v
        x -= v


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.V = (1 << n)-1
        self.adj = {}
        for i in range(n):
            self.adj[1 << i] = 0
        for i, j in edges:
            x, y = 1 << i, 1 << j
            assert x != y and not self.adj[x] & y
            self.adj[x] |= y
            self.adj[y] |= x
        assert all(q.bit_count() == 3 for q in self.adj.values())
        assert self.components(self.V) == [self.V]
        assert all(len(self.components(self.V ^ v)) == 1 for v in sites(self.V))

    def nb(self, x):
        r = 0
        for v in sites(x):
            r |= self.adj[v]
        return r

    def outside(self, x):
        return self.nb(x) & ~x

    def cut(self, x):
        return sum((self.adj[v] & ~x).bit_count() for v in sites(x))

    def components(self, x, two=False):
        result = []
        while x:
            y = x & -x
            while True:
                z = y | self.nb(y)
                if two:
                    z |= self.nb(z)
                z &= x
                if z == y:
                    break
                y = z
            result.append(y)
            x &= ~y
        return result


def gadget(host, ends):
    # Replace a selected edge by a string of diamonds K4 minus one edge.
    n, E = host
    E = set(tuple(sorted(e)) for e in E)
    for a, b, copies in ends:
        E.remove(tuple(sorted((a, b))))
        for _ in range(copies):
            E.add((a, n))
            E.update((n+i, n+j) for i, j in combinations(range(4), 2)
                     if (i, j) != (0, 1))
            a = n+1
            n += 4
        E.add((a, b))
    return Graph(n, E)


K4 = (4, list(combinations(range(4), 2)))
prism = (6, [(i, (i+1) % 3) for i in range(3)]
         + [(i+3, (i+1) % 3+3) for i in range(3)]
         + [(i, i+3) for i in range(3)])
fixtures = [
    gadget(K4, [(0, 1, 1), (2, 3, 1)]),
    gadget(K4, [(0, 1, 2), (2, 3, 1)]),
    gadget(prism, [(0, 3, 1), (1, 4, 1), (2, 5, 1)]),
    gadget(prism, [(0, 1, 1), (1, 2, 1)])
]


def shores(G):
    # Every two-vertex trap in any marking avoiding the body with ≥3 marks
    # is covered by this enumeration. The examples test topology only.
    choices = {}
    for x, y in combinations(sites(G.V), 2):
        for u in G.components(G.V ^ (x | y)):
            if (G.V ^ u).bit_count() < 3:
                continue
            assert G.outside(u) == (x | y)
            s = u
            for v in [x, y]:
                a = (G.adj[v] & u).bit_count()
                assert a in (1, 2)
                if a == 2:
                    s |= v
            assert G.cut(s) == 2
            assert len(G.components(s)) == len(G.components(G.V ^ s)) == 1
            assert sum(bool(G.adj[v] & ~s) for v in sites(s)) == 2
            choices[u] = s
    conflicts = 0
    for u, v in combinations(choices, 2):
        if u & v:
            continue
        if choices[u] & choices[v]:
            assert G.outside(u) & v and G.outside(v) & u
            conflicts += 1
    return len(choices), conflicts


def direct_flow(G, starts, target):
    # Unit split-vertex network. Repeatedly augment one path.
    s = ('source',)
    t = ('target',)
    edges = {}
    def arc(a, b):
        edges.setdefault(a, set()).add(b)
        edges.setdefault(b, set())
    for v in sites(G.V):
        arc((v, 0), (v, 1))
        for w in sites(G.adj[v]):
            arc((v, 1), (w, 0))
    for v in sites(starts):
        arc(s, (v, 0))
    for w in sites(target):
        arc((w, 1), t)
    f = 0
    while True:
        Q = deque([s])
        prev = {s: None}
        while Q and t not in prev:
            v = Q.popleft()
            for w in edges.get(v, ()):
                if w not in prev:
                    prev[w] = v
                    Q.append(w)
        if t not in prev:
            return f
        v = t
        while v != s:
            u = prev[v]
            edges[u].remove(v)
            edges[v].add(u)
            v = u
        f += 1


def submasks(q):
    x = q
    while True:
        yield x
        if not x:
            return
        x = (x-1) & q


def residual(G, A, X, Z):
    d = X.bit_count()
    assert not A & X and direct_flow(G, X, A) == d

    def f(w):
        v = G.outside(w)
        return v.bit_count()+(X & ~(w | v)).bit_count()

    cases = []
    K = 0
    old = [0, 0, 0]
    for w in submasks(G.V ^ A):
        z = f(w) - d
        assert z >= 0
        if z > 2:
            continue
        for i in range(z, 3):
            old[i] |= w
        cases.append((w, z))
        if w and not w & Z and G.outside(w).bit_count() == 2:
            K = max(K, w.bit_count())
    assert f(old[0]) == d
    prev = old[0]
    budget = d
    for h in (1, 2):
        u = prev | X | Z
        b = ((u | G.nb(u) | G.nb(G.nb(u))) & ~(prev | A))
        new = prev
        for v in sites(b):
            W = 0
            for w, z in cases:
                if z <= h and w & v:
                    W |= w
            assert not W or f(W) <= d+h
            new |= W
        budget += h*b.bit_count()
        assert f(new) <= budget
        if h == 1:
            assert new == old[1]
        prev = new
    R = prev
    missed = 0
    for w, z in cases:
        if not w & ~R:
            continue
        D = [s for s in G.components(w, two=True) if s & ~R]
        assert len(D) == 1 and not D[0] & R
        U = D[0]
        assert z == 2 and not U & Z
        assert G.outside(U).bit_count() == 2 and U.bit_count() <= K
        missed += 1

    available = G.V & ~(A | X | R | G.outside(R))
    # It is enough to bound the greatest size of a candidate W missing
    # N[R] in every inequality f_X(U)+|W minus (N[U] union X)| <= d+2.
    maximum = 0
    for w, z in cases:
        cover = available & (w | G.nb(w))
        maximum = max(maximum, min(available.bit_count(), cover.bit_count()+2-z))
    assert maximum <= K+4
    if available:
        # Direct witnesses confirming the min-cut check on some candidates.
        candidates = [available]
        if maximum < available.bit_count():
            candidates.append(sum(list(sites(available))[:maximum+1]))
        for W in candidates:
            value = min(d+z + (W & ~(U | G.nb(U) | X)).bit_count() for U, z in cases)
            direct = direct_flow(G, X | W, A)
            assert min(d+3, direct) == min(d+3, value)
    return len(cases), missed, K, G.outside(old[2]).bit_count(), G.outside(R).bit_count()


for n in (2451, 2452):
    # Compare 2^(n/200) with 2n without floating point.
    assert ((1 << n) >= (2*n)**200) == (n == 2452)
print("two-shore threshold 2452")
for G in fixtures:
    print("order", G.n, "shores, disjoint-body overlaps", shores(G))
    A = (1 << (4 if G.n in (12, 16) else 6))-1
    x = 1 << A.bit_count()
    y = 1 << (G.n-3)
    for X, Z in ((0, 0), (x, 0), (0, y), (x, y), (x | y, 0)):
        if direct_flow(G, X, A) < X.bit_count():
            continue
        data = residual(G, A, X, Z)
        if X == Z == 0:
            assert data[3] and data[4] == 0
        print(" d,z", X.bit_count(), Z.bit_count(),
              "eligible, exceptions, K, old boundary, new boundary", data)
print("finite topology checks passed")
