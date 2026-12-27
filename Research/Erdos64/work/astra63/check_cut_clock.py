"""Small controls of the connected-layer maximum and price clock.
The physical fixtures contain dyadics and test only the indicated identities.
"""
from itertools import combinations, product
from collections import defaultdict
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable assertions")


def powers(d):
    return d >= 4 and d & (d-1) == 0


def join(a, b):
    G = defaultdict(set)
    for x, y in list(a)+list(b):
        assert x != y and x not in G[y]
        G[x].add(y)
        G[y].add(x)
    return G


def simple_paths(G, a, b):
    def walk(x, P):
        if x == b:
            yield P
            return
        for y in G[x]:
            if y not in P:
                yield from walk(y, P+(y,))
    yield from walk(a, (a,))


def paths_through(G, left, right):
    pairs = []
    for x, y in [right, right[::-1]]:
        for P in simple_paths(G, left[0], x):
            for Q in simple_paths(G, left[1], y):
                if set(P).isdisjoint(Q):
                    pairs.append((P, Q))
    return sorted(pairs, key=lambda q: sum(map(len, q)))


def caps(G, P, Q, F):
    t = len(P)+len(Q)-2
    options = []
    for x in P:
        for y in Q:
            for q in simple_paths(G, x, y):
                if not set(q[1:-1]).isdisjoint(P+Q):
                    continue
                a, b = P.index(x), Q.index(y)
                l = P[:a]+q+Q[:b][::-1]
                r = P[a+1:][::-1]+q+Q[b+1:]
                assert len(set(l)) == len(l) and len(set(r)) == len(r)
                assert len(l)+len(r)-2 == t+2*(len(q)-1)
                for p in [0, 2, 4, 8, 16]:
                    if p > 0 and (F+len(l)-1) % 2:
                        continue
                    if p <= min(len(l), len(r))-1 and max(len(l), len(r))-1 <= p+2*t+1:
                        options.append((p, l, r))
    assert options
    return max(options)


diamond = [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
active = (4, [(0, 3), (1, 2), (1, 3), (2, 3)], (0, 1), (0, 2))
rung = (6, [(x+2, y+2) for x, y in diamond]+[(0, 2), (1, 3)], (0, 1), (0, 1))
unit = (2, [(0, 1)], (0, 1), (0, 1))
prism = (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (2, 5)],
         (0, 3), (1, 4))
fixtures = [active, rung, unit, prism]


def chain(word, flip):
    E = list(diamond)
    n, last, F, b = 4, (0, 1), 0, 3
    data = []
    checked = 0
    for idx in word:
        m, A, left, right = fixtures[idx]
        A = [(x+n, y+n) for x, y in A]
        left = tuple(x+n for x in left)
        right = tuple(x+n for x in right)
        if flip:
            right = right[::-1]
        local = join(A, [])
        pair = paths_through(local, left, right)[-1]
        P, Q = pair
        t = len(P)+len(Q)-2
        p, l, r = caps(local, P, Q, F)
        data.append((F, t, p, l, r, pair))
        F += t+2
        E += A + list(zip(last, left))
        n += m
        last = right
        new = join(E, [])
        assert all(len(new[x]) == (2 if x in right else 3) for x in new)
        old = max(len(a)-1 for a in simple_paths(local, *right))
        b = max(b+t+2, old)
        assert b == max(len(a)-1 for a in simple_paths(new, *right))
    M = max(t+2 for _, t, *_ in data)
    C0 = b-F
    for i, (X, t, p, l, r, _) in enumerate(data):
        assert p <= X+M+C0
        for j, (Y, s, q, left, *_rest) in enumerate(data):
            if j <= i:
                continue
            # Induce exactly the selected cycle by taking used paths and seams.
            A = set()
            def use(Q):
                A.update(tuple(sorted((x, y))) for x, y in zip(Q, Q[1:]))
            use(r)
            use(left)
            for a in range(i+1, j):
                for W in data[a][-1]:
                    use(W)
            # Join touched vertices in the two path fragments at each gap.
            for a in range(i, j):
                sites = (data[a][4][0], data[a][4][-1])
                next_sites = (data[a+1][3][0], data[a+1][3][-1])
                for u in sites:
                    for v in next_sites:
                        if v in new[u]:
                            A.add(tuple(sorted((u, v))))
            C = join(A, [])
            assert all(len(z) == 2 for z in C.values())
            seen = {next(iter(C))}
            while True:
                bigger = seen.union(*(C[x] for x in seen))
                if bigger == seen:
                    break
                seen = bigger
            assert len(seen) == len(C)
            H = Y-X+len(r)-1-t+len(left)-1
            assert H == len(C)
            assert H % 2 == (X+len(l)-1+Y+len(left)-1) % 2
            for x in range(X, X+t+2):
                for y in range(Y, Y+s+2):
                    assert abs(H-(y-x+p+q)) <= 4*M
            checked += 1
    return checked


print("physical cap and shift checks", sum(chain(word, f)
      for word in product(range(len(fixtures)), repeat=3) for f in (False, True)))

# Exhaustive two-reduction semigroup test at small T, with the threshold in the note.
tests = 0
for T in range(2, 17):
    n = (T+1)**2+40
    for u, v in combinations(range(T+1), 2):
        if v-u not in (1, 2):
            continue
        S = 1
        for _ in range(n):
            S |= (S << u) | (S << v)
        assert all((S >> d) & 1 for d in range((T+1)**2, n+1) if not d % 2)
        tests += 1
print("two-reduction menus", tests)

checks = 0
for e in range(1, 13):
    lam = Fraction(1, 1 << e)
    R = 256 << e
    for w in [1, 2, 8, 32]:
        D = R*w//2
        assert powers(D)
        for u, v, p, q in product((0, w-1), (0, w-1), (0, w), (0, w)):
            gap = D+3*w+v-u
            assert w <= gap+p+q-D <= lam*gap
            checks += 1
        for j in range(e+1, e+7):
            p = 1 << j
            for q in (2*p, 4*p, 8*p):
                for offset in (1, int(lam*p)):
                    gap = q-p+offset
                    assert 1 <= gap+p+q-2*q <= lam*gap
                    checks += 1
print("porosity and translated-image checks", checks)

# Paired even and odd prices, sampled as arbitrary sets, including the unit convention.
menus = [(1,), (4,), (4, 6, 10), (4, 5, 11), (8, 4, 12), (8, 7, 9)]
checks = 0
for A, B in product(menus, repeat=2):
    for i in range(1, 16):
        if any(powers(a+b+2*i) for a, b in product(A, B)):
            continue
        for phase in [0, 1]:
            X = {(p-phase)//2 for p in A if p % 2 == phase and
                 (p == 1 or any(powers(p+q) for q in A))}
            Y = {(p-phase)//2-i for p in B if p % 2 == phase and
                 (p == 1 or any(powers(p+q) for q in B))}
            assert X.isdisjoint(Y)
            checks += 1
print("inactive-rung exclusions", checks)

# Contact hull check with repeated incidences on both tracks. Only real
# distinct contacts are counted. No assumption of maximum degree.
def components(G, allowed):
    remaining = set(allowed)
    while remaining:
        A = {min(remaining)}
        while True:
            H = A | (set.union(*(G[x] for x in A)) & remaining)
            if H == A:
                break
            A = H
        remaining -= A
        yield A


def check_hulls(G, D, P, Q):
    def hull(P):
        X = set(P)
        for x, y in combinations(P, 2):
            for q in simple_paths(G, x, y):
                if set(q[1:-1]) <= D:
                    X.update(q)
        return X

    X, Y = hull(P), hull(Q)
    if X & Y:
        return 0
    touched = bool(any(v in Y for u in X for v in G[u]))
    for U in components(G, D-X-Y):
        boundary = set.union(*(G[x] for x in U))-U
        a, b = boundary & X, boundary & Y
        assert len(a) <= 1 and len(b) <= 1 and a | b == boundary
        if len(a) != 1 or len(b) != 1:
            continue
        touched = True
        x, y = min(a), min(b)
        A, B = G[x] & U, G[y] & U
        roots = [min(A) if len(A) == 1 else x, min(B) if len(B) == 1 else y]
        if roots[0] == roots[1]:
            assert A == B and len(A) == 1
            continue
        K = U | set(roots)
        for v in K:
            nbr = G[v] & (U if v in (x, y) else K)
            assert len(nbr) >= (2 if v in roots else 3)
    assert touched
    return 1


checks = disjoint = 0
for d in range(2, 6):
    D = set(range(d))
    internal = [(i, i+1) for i in range(d-1)]
    choices = [1, 2, 3, 4, 8, 12, 5, 10, 15]
    for code in product(choices, repeat=d):
        if any(i.bit_count()+1+(0 < j < d-1) < 3 for j, i in enumerate(code)):
            continue
        E = [(j, d+k) for j, a in enumerate(code) for k in range(4) if (a >> k) & 1]
        G = join(internal, E)
        P, Q = {d, d+1} & set(G), {d+2, d+3} & set(G)
        if P and Q:
            checks += 1
            disjoint += check_hulls(G, D, P, Q)
print("contact hulls checked; disjoint", checks, disjoint)

print("all local clock checks passed")
