"""Structural and arithmetic controls for the two-cut arguments. Not a census."""
from collections import Counter
from itertools import combinations, product
from random import Random
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def skeleton(n, E):
    return n, [tuple(sorted(e)) for e in E]


K4 = skeleton(4, combinations(range(4), 2))
prisms = [skeleton(2*k, [(i, (i+1) % k) for i in range(k)]
                   + [(i+k, (i+1) % k+k) for i in range(k)]
                   + [(i, i+k) for i in range(k)]) for k in (3, 4, 5, 6)]
petersen = skeleton(10, [(i, (i+1) % 5) for i in range(5)]
                    + [(i+5, (i+2) % 5+5) for i in range(5)]
                    + [(i, i+5) for i in range(5)])
dipole = skeleton(2, [(0, 1)]*3)


def connected(n, E, removed=()):
    A = [set() for _ in range(n)]
    for i, (x, y) in enumerate(E):
        if i not in removed:
            A[x].add(y)
            A[y].add(x)
    S = set(range(n))
    parts = []
    while S:
        comp = {min(S)}
        while True:
            new = comp.union(*(A[v] for v in comp))
            if new == comp:
                break
            comp = new
        S -= comp
        parts.append(comp)
    return parts


def verify_cubic(n, E):
    assert Counter(x for e in E for x in e) == {i: 3 for i in range(n)}
    assert all(len(connected(n, E, (i,))) == 1 for i in range(len(E)))


def circuits(n, E):
    A = [[] for _ in range(n)]
    for j, (u, v) in enumerate(E):
        A[u].append((v, j))
        A[v].append((u, j))
    def dfs(start, u, V, J):
        for v, j in A[u]:
            if j in J:
                continue
            if v == start:
                if j > J[0]:
                    yield J+(j,)
            elif v > start and v not in V:
                yield from dfs(start, v, V | {v}, J+(j,))
    for s in range(n):
        yield from dfs(s, s, {s}, ())


def tree_caps(n, W, C, left, right):
    # Extend the through forest to a spanning tree, then compute both caps.
    assert not (set(C) - set(W))
    tree = list(C)
    for e in W:
        if e not in tree and len(connected(n, tree+[e])) < len(connected(n, tree)):
            tree.append(e)
    assert len(tree) == n-1 and len(connected(n, tree)) == 1
    def dist(x, y):
        S = {x}
        for i in range(n):
            if y in S:
                return i
            S |= {a for a, b in tree if b in S} | {b for a, b in tree if a in S}
        assert False
    l, r = dist(*left), dist(*right)
    assert (l+r-len(C)) % 2 == 0


def pair_check(n, E):
    verify_cubic(n, E)
    C = list(circuits(n, E))
    accepted = rigid = varied = 0
    for x, y in combinations(range(len(E)), 2):
        W = [e for i, e in enumerate(E) if i not in (x, y)]
        if len(set(W)) < len(W) or len(connected(n, W)) != 1:
            continue
        if any(len(c) in (4, 8) and x not in c and y not in c for c in C):
            continue
        through = [c for c in C if x in c and y in c]
        assert through
        for c in through:
            tree_caps(n, W, [E[i] for i in c if i not in (x, y)], E[x], E[y])
        accepted += 1
        L = sorted(set(len(c)-2 for c in through))
        if any(b-a <= 2 for a, b in zip(L, L[1:])):
            varied += 1
        else:
            # These primitive controls have no nonbare off-mark links.
            assert n == 2 and W == [(0, 1)] and L == [0]
            rigid += 1
    return accepted, varied, rigid


def splice(nodes, labels):
    # Each node is a cubic atom. A class uses an ordered sequence of atom
    # marker edges and joins their ends cyclically in the supplied order.
    base = []
    tot = 0
    for n, E in nodes:
        base.append(tot)
        tot += n
    marks = {p for cls in labels for p in cls}
    assert len(marks) == sum(map(len, labels))
    V = [(base[i]+x, base[i]+y) for i, (_, E) in enumerate(nodes)
         for j, (x, y) in enumerate(E) if (i, j) not in marks]
    actual = set()
    for group in labels:
        g = []
        for (i, j), (k, l) in zip(group, group[1:]+group[:1]):
            g.append(len(V))
            V.append((base[i]+nodes[i][1][j][1], base[k]+nodes[k][1][l][0]))
        actual.add(tuple(sorted(g)))
    n, E = skeleton(tot, V)
    verify_cubic(n, E)
    assert len(E) == len(set(E))
    pairs = {tuple(sorted((a, b))) for g in actual for a, b in combinations(g, 2)}
    recovered = {p for p in combinations(range(len(E)), 2) if len(connected(n, E, p)) > 1}
    assert recovered == pairs
    for group in actual:
        sides = connected(n, E, group)
        assert len(sides) == len(group)
        for S in sides:
            cut = [(a, b) for a, b in E if (a in S) != (b in S)]
            assert len(cut) == 2
            assert len({a if a in S else b for a, b in cut}) == 2
            # Every retained edge survives on a cycle of this very side.
            for g, (x, y) in enumerate(E):
                if x in S and y in S:
                    assert S in connected(n, E, group+(g,))
    return n, len(labels), len(pairs)


for G in [dipole, K4, petersen]+prisms:
    print("cubic cap n, accepted / varied / ladder", G[0], pair_check(*G))
for j in range(2, 7):
    print("single class; sites, classes, cuts", splice([K4]*j, [[(i, 0) for i in range(j)]]))
print("mixed classes; sites, classes, cuts", splice(
    [K4, prisms[0], K4, K4, K4, K4, prisms[1], K4],
    [[(0, 0), (1, 0), (2, 0)], [(1, 1), (3, 0)], [(3, 1), (4, 0), (5, 0)],
     [(3, 2), (6, 0)], [(0, 1), (7, 0)]]))


def power_ge(n):
    return 1 << (n-1).bit_length()


def grid(a, b):
    # All even offsets beginning at zero obtainable with a ones and b twos.
    return {i+2*j for i in range(a+1) for j in range(b+1) if (i+2*j) % 2 == 0}


for a, b in product(range(50), repeat=2):
    assert set(range(0, a+b, 2)) <= grid(a, b)

# Test the exact three-position closure arithmetic, including all parity patterns.
cases = 0
for B in list(range(2, 30))+[100, 2451, 5354, 20000]:
    T = max(8, power_ge(2*(B+1)+1))
    L, M = 15*T+6, B+2
    D = power_ge(32*M*(M+2*L))
    assert D-5*M >= 12*M*(M+2*L)
    for entries in product((0, B), repeat=3):
        for left in product((1, B), repeat=3):
            right = [1+(u+v+1) % 2 for u, v in zip(entries, left)]
            for g, h in product((D-5*M, D-4*M, D-4*M-1), repeat=2):
                F = [0, g, g+h]
                phases = [(x+c) % 2 for x, c in zip(F, left)]
                ok = False
                for i, j in combinations(range(3), 2):
                    if phases[i] == phases[j]:
                        H = F[j]-F[i]+right[i]-entries[i]+left[j]
                        assert not H % 2
                        delta = D*(j-i)-H
                        assert 0 <= delta <= 11*M <= 12*M-3
                        ok = True
                assert ok
                cases += 1
print("bounded-cost phase trials", cases)

for C in (2, 3, 7, 50, 2451, 5354, 30000):
    T = power_ge(2*(128*C+1)+1)
    L = 15*T+7
    theta = Fraction(1, 2*L)
    alpha = theta/(4*(C+2))
    R = power_ge(2048*alpha.denominator)
    assert (R//4-5)*alpha/2 >= 100
    assert (1-Fraction(28, 128))*8*L - (L-1) >= 8*L*theta*L
print("mean-cost arithmetic passed")

# Mixed one/two-step reserve for string interpolation.
for B in range(2, 80):
    for q in range(1, B+1, 2):
        values = {2*i+x for i in range(B+1) for x in (0, q)}
        assert set(range(q-1, 2*B+2)) <= values
        assert 2*B+1-(q-1) >= B
    Q = 64*(B+1)**3
    C = B*(B+1)
    assert Q//B-2-(2*B+3)-3*C >= Q/(4*B)
    for s in (0, 1, 2, 100):
        n = Q*(s+1)
        p = (n+1-2*B*(s+1)-s)//B
        assert p-(2*B+1)*(s+1)-3*C >= n/(4*B)
print("string reserve and margin arithmetic passed")

# Check the subsampling convention for the entropy-based mean estimate.
# Consecutive retained labels leave at least two interior active layers.
for gap in range(1, 31):
    available = 3*gap-1
    for ones in range(available+1):
        assert set(range(0, 2*gap+1, 2)) <= grid(ones, available-ones)
for C in (2, 3, 8, 124, 5354):
    T = power_ge(2*(128*C+1)+1)
    L = 15*T+7
    theta = Fraction(1, 2*L)
    J = int(4*C/theta)
    K = 2*(2*J+1)*(J+1)
    rho0 = theta/(6*K*(C+3))
    for h in (8*L, 16*L, 100*L+1, 10**12+L):
        assert theta*h/(6*K*((C+2)*h+1)) >= rho0
print("mean entropy step and density checks passed")
