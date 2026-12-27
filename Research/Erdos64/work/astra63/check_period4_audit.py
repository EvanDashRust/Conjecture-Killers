"""Independent period-four menu and short-intersection controls. Python 3.10+.
The non-P pricing test uses inequalities on turn counts instead of a
phase-transfer enumeration. No host-order search is involved.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product

P = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))
X = P + ((2, 5), (5, 6), (6, 0))


def shifted(edges, amount):
    return tuple((a+amount, b+amount) for a, b in edges)


Y = X + shifted(P, 10) + ((3, 10), (6, 11))
Z = X + shifted(X, 10) + ((3, 13), (6, 14))
W = Y + shifted(P, 20) + ((1, 20), (13, 22))
DATA = dict(P=P, X=X, Y=Y, Z=Z, W=W)
SKIP = {'X': {(3, 5), (4, 6), (3, 6), (4, 5)},
        'Y': {(1, 13), (4, 13), (5, 13)},
        'Z': {(4, 16), (5, 15)},
        'W': {(21, 23), (21, 24), (23, 24)}}
MENUS = {}
PORTS = {}


def local_tables():
    for name, edges in DATA.items():
        g = defaultdict(set)
        for x, y in edges:
            assert x != y and y not in g[x]
            g[x].add(y)
            g[y].add(x)
        assert {len(r) for r in g.values()} <= {2, 3}
        ports = tuple(sorted(v for v in g if len(g[v]) == 2))
        PORTS[name] = ports
        table = {}
        for x, y in combinations(ports, 2):
            costs = set()
            todo = [(x, frozenset((x,)))]
            while todo:
                u, seen = todo.pop()
                if u == y:
                    costs.add(len(seen))
                else:
                    todo.extend((v, seen | {v}) for v in g[u] - seen)
            table[x, y] = frozenset(costs)
        MENUS[name] = table
    print("Piece order and available sockets",
          [(n, len(set(sum(E, ()))), len(PORTS[n])) for n, E in DATA.items()])


def sums(A, B):
    return frozenset(x+y for x in A for y in B)


def power(x):
    return x >= 4 and not x & (x-1)


def local_permutations():
    for name, table in MENUS.items():
        if name == 'P':
            continue
        ports = PORTS[name]
        base = set(table) - SKIP[name]
        options = [None]
        if name == 'X':
            options.extend((1, t) for t in (3, 4, 5, 6))
        if name == 'Y':
            options.extend(((12, 13), (13, 14)))
        for ban in options:
            legal = base-{ban}
            assert any(all(tuple(sorted(pair)) in legal for pair in zip(ports, perm))
                       for perm in permutations(ports))
            independent = max(len(U) for size in range(len(ports)+1)
                              for U in combinations(ports, size)
                              if not legal.intersection(combinations(U, 2)))
            assert independent == (3 if name == 'W' else 2)
        print("Permutation and independence controls", name, len(options), "ban choices")

    parallel = set()
    for name, other in combinations_with_replacement(DATA, 2):
        for u, A in MENUS[name].items():
            for v, B in MENUS[other].items():
                if not any(map(power, sums(A, B))):
                    parallel.add((name, other, A, B))
    p = MENUS['P'][0, 1]
    t = MENUS['P'][0, 2]
    a = MENUS['X'][3, 4]
    d = MENUS['X'][3, 6]
    assert parallel == {('P', 'X', p, d), ('X', 'X', a, d), ('X', 'X', d, a),
                        ('P', 'Y', t, MENUS['Y'][1, 13])}


def short_prices():
    def p_cost(r, j):
        return frozenset(2*r+j+3*i+d for i in range(r-j+1) for d in range(j+1))

    for r, allowed in [(3, {0, 3}), (4, set()), (5, {1}), (6, {0, 5, 6}), (8, set())]:
        missing = {j for j in range(r+1) if not any(map(power, p_cost(r, j)))}
        assert missing == allowed

    outer = [MENUS['X'][pair] for pair in ((3, 4), (1, 3), (3, 5), (3, 6))]
    for r, j in [(2, 0), (2, 1), (3, 1), (3, 2), (3, 3),
                 (5, 1), (5, 2), (7, 1)]:
        for menu in outer:
            assert any(map(power, sums(p_cost(r, j), menu)))
    b = MENUS['X'][1, 3]
    assert all(any(map(power, sums(p_cost(3, j), b))) for j in range(4))
    assert not any(map(power, sums(p_cost(2, 2), b)))
    assert not any(map(power, sums(p_cost(4, 0), b)))
    print("Short pure-P and one-X price exclusions passed.")

    # A second directed F starts on the same seam X--A. Allow its remaining
    # three vertices to use any subset of the first triple, in any order.
    def cycle_edges(seq):
        return {frozenset((v, seq[i-1])) for i, v in enumerate(seq)}

    def has_P_square(edges):
        # A square exists iff two P sites have two common P neighbors.
        adj = defaultdict(set)
        for edge in edges:
            if 0 not in edge:
                u, v = edge
                adj[u].add(v)
                adj[v].add(u)
        return any(len(adj[u] & adj[v]) >= 2 for u, v in combinations(adj, 2))

    counts = Counter()
    C = [0, 1, 2, 3, 4]
    for rest in permutations(range(2, 8), 3):
        D = [0, 1, *rest]
        if C == D:
            continue
        E = cycle_edges(C) | cycle_edges(D)
        if any({e for e in E if e <= set(seq)} != cycle_edges(seq) for seq in (C, D)):
            counts['chord'] += 1
            continue
        if has_P_square(E):
            counts['square'] += 1
            continue
        common = {i for i in range(5) if C[i] == D[i]}
        assert set(C) & set(D) == {C[i] for i in common}
        if 4 in common:
            assert common == {0, 1, 4}
            counts['pure six'] += 1
        else:
            assert common in ({0, 1}, {0, 1, 2}, {0, 1, 2, 3})
            counts['one X, P count '+str(11-2*len(common))] += 1
    print("Two F intersection patterns with labelled fresh sites", sorted(counts.items()))


def profiles():
    all_non_p = {m for name, table in MENUS.items() if name != 'P' for m in table.values()}
    normal = {m for name, table in MENUS.items() if name != 'P'
              for pair, m in table.items() if pair not in SKIP[name]}
    assert min(max(m)-2*min(m) for m in normal) >= 1
    assert min(max(m)-2*min(m) for m in all_non_p) >= -1
    for m in all_non_p:
        assert all(b-a <= 6 for a, b in zip(sorted(m), sorted(m)[1:]))

    reduced = [[frozenset((0,))]]
    for _ in range(10):
        candidates = {sums(A, B) for A in reduced[-1] for B in normal}
        # Deliberately test strict containment against the full candidate list.
        reduced.append([S for S in candidates if not any(T < S for T in candidates)])

    def long_interval(S):
        return any(set(range(a, max(a+5, 2*a+8)+1)) <= S for a in S)

    assert all(long_interval(S) for S in reduced[-1])
    print("Minimal menu counts, k=0..10", list(map(len, reduced)))

    # The phase displacement bounds force
    #   r+e-k-4 <= 4j <= r+k+6-3e.
    # Between two prescribed diagonals a 0-step and a 2-step at P are
    # both necessary. Hence 3j <= r+4-2e even with a free pivot.
    # This larger test domain requires no enumeration of the P/X order.
    failures = set()
    tested = 0
    for e, k in product((0, 1), range(10)):
        available = normal if k == 1 else reduced[k]
        table = [(sums(A, B), B if e else (A if k else frozenset()))
                 for A in available for B in (all_non_p if e else [frozenset((0,))])]
        for j in range(5):
            lo = max(1-e, 3-k-e, j, 4*j-k-6+3*e, 3*j-4+2*e)
            hi = 4*j+k+4-e
            for r in range(lo, hi+1):
                costs = {2*r+j+3*i+w for i in range(r-j+1) for w in range(j+1)}
                wanted = {D-c for D in (4, 8, 16, 32, 64, 128, 256, 512) for c in costs}
                for S, lone in table:
                    tested += 1
                    assert max(costs)+max(S) < 512
                    if S.isdisjoint(wanted):
                        assert k+e <= 1
                        failures.add((r, j, tuple(sorted(lone))))
    expected = {(3, 0, ()), (5, 1, ()), (2, 2, (3, 4, 6, 7)),
                (3, 0, (3, 5, 6)), (4, 0, (3, 4, 6, 7)), (4, 1, (2, 5, 9, 10, 12))}
    assert failures == expected
    print("Relaxed count-only tests", tested, "misses", sorted(failures))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    local_tables()
    local_permutations()
    short_prices()
    profiles()
    print("All assertions passed.")
