"""Finite checks for support_quota.md. Standard library, assertions on."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache

assert __debug__
stats = Counter()


def low(n):
    return n & -n


def submasks(n):
    x = n
    while True:
        yield x
        if x == 0:
            return
        x = (x - 1) & n


def oneplus(n):
    # Polynomial bits for (1+x)^n in characteristic two.
    return sum(1 << j for j in submasks(n))


def multiply(x, y):
    p = 0
    while x:
        p ^= y << (low(x).bit_length()-1)
        x ^= low(x)
    return p


def check_host(n, edges, weights, selected_only=False):
    m = len(edges)
    all_edges = (1 << m) - 1
    units = [low(k) for k in weights]
    total = range(1 << m)
    size = [sum(w for j, w in enumerate(weights) if S >> j & 1)
            for S in total]
    cheapest = [sum(w for j, w in enumerate(units) if S >> j & 1)
                for S in total]
    rank = []
    R = []
    even = []
    for S in total:
        deg = [0]*n
        parent = list(range(n))
        bill = 0
        merges = 0
        for j in sorted(range(m), key=lambda i: -units[i]):
            if S >> j & 1:
                a, b = edges[j]
                deg[a] += 1
                deg[b] += 1
                u, v = parent[a], parent[b]
                if u == v:
                    bill += units[j]
                else:
                    merges += 1
                    parent = [u if a == v else a for a in parent]
        rank.append(S.bit_count()-merges)
        R.append(bill)
        if not any(d % 2 for d in deg):
            even.append(S)
    even_set = set(even)
    circuits = [S for S in even if rank[S] == 1]
    costly = {S for S in circuits if low(size[S]) == size[S]}
    assert all(size[c] >= 3 for c in circuits)
    assert len(even) == 1 << rank[-1]

    @lru_cache(None)
    def parts(S):
        if S == 0:
            return ((),)
        return tuple((c,)+p for c in circuits if (c & low(S)) and c & S == c
                     for p in parts(S ^ c))

    B, terms, nond, phase = {}, {}, {}, {}
    for S in even:
        ps = parts(S)
        assert len(ps) % 2 == 1
        p = q = a = 0
        score = 0
        for P in ps:
            assert sum(size[c] for c in P) == size[S]
            score = max(score, sum(size[c]-low(size[c]) for c in P))
            z = 1
            for c in P:
                z = multiply(z, (1 << size[c]) ^ oneplus(size[c]))
            p ^= z
            if not any(c in costly for c in P):
                q ^= z
            if all(size[c] % 3 for c in P):
                a ^= 1
        B[S] = min(size[S]-R[S], score)
        independent = 0
        for U in even:
            if U & S == U:
                V = S ^ U
                assert V in even_set
                independent ^= oneplus(size[V]) << size[U]
        assert p == independent
        assert p.bit_length()-1 <= B[S]
        terms[S], nond[S], phase[S] = p, q, a
        stats["even support partitions"] += len(ps)

    def evaluate(F):
        P = Q = 0
        M = 0
        for S in even:
            if S & F == S:
                P ^= terms[S]
                Q ^= nond[S]
                M = max(M, B[S])
        return P, Q, M

    trials = [all_edges] if selected_only else list(total)
    packed = [S for S in even for p in parts(S)
              if all(c in costly for c in p)]
    for F in trials:
        assert R[F] == min(cheapest[F^t] for t in submasks(F) if rank[t] == 0)
        P, Q, M = evaluate(F)
        delta = R[F]-M//2
        if P:
            assert low(P).bit_length()-1 >= R[F]
            reflected = 0
            for i in range(P.bit_length()):
                if P >> i & 1:
                    reflected ^= oneplus(i)
            assert reflected == P and delta <= 0
        assert P.bit_length()-1 <= M
        inverse = 0
        witness = False
        for S in packed:
            if S & F == S:
                z, _, _ = evaluate(F^S)
                inverse ^= z
                witness |= R[F]-R[F^S] >= delta
        assert inverse == Q
        if Q:
            assert witness
        stats["weighted graphs"] += 1
        if not any(c & F == c for c in costly) and delta > 0:
            eligible = [s for s in even if s & F == s and phase[s]]
            h = m+1
            for I in submasks(F):
                cost = R[F]-R[F^I]
                assert 0 <= cost <= cheapest[I]
                if cost < delta:
                    assert sum(1 for s in eligible if s & I == 0) % 2 == 0
                    stats["eligible erasures"] += 1
                else:
                    h = min(h, I.bit_count())
            assert len(eligible) >= (1 << h)
            for I in submasks(F):
                j = I.bit_count()
                if j < h:
                    fibers = Counter(s & I for s in eligible)
                    assert all(v % 2 == 0 and v >= 1 << (h-j)
                               for v in fibers.values())
                    stats["membership fibers"] += len(fibers)
            stats["positive quota without dyadics"] += 1
    return R[-1], evaluate(all_edges)[2], len(costly), sum(phase.values())


def main():
    k5 = list(combinations(range(5), 2))
    for weights in [(1,)*10, (1,2,1,2,1,3,2,7,4,3),
                    (2,2,2,2,1,1,1,1,1,1), (1,2,4,2,2,4,4,2,1,1)]:
        check_host(5, k5, weights)
    k4 = list(combinations(range(4), 2))
    first = check_host(4, k4, [2 if i == 0 else 1 for i, j in k4])
    assert first == (3, 4, 0, 4)
    print("Spoke control (R,B,dyadics,phase supports)", first)
    joined = k4 + [(i+3 if i else 0, j+3) for i, j in k4]
    twins = check_host(7, joined, [2 if i == 0 else 1 for i, j in joined],
                       selected_only=True)
    assert twins == (6, 8, 0, 16)
    print("Two copies (R,B,dyadics,phase supports)", twins)
    prism = [(0,1), (1,2), (2,0), (3,4), (4,5), (5,3),
             (0,3), (1,4), (2,5)]
    second = check_host(6, prism, (2,4,4,4,4,4,4,4,8))
    assert second[:3] == (14, 24, 0)
    print("Prism control (R,B,dyadics,phase supports)", second)
    for count in (2, 3):
        edges = [(0,1)]*count + [(0,2), (1,2), (2,3), (1,3)]
        check_host(4, edges, (2,)*count+(1,3,2,1))
    print("Totals", sorted(stats.items()))
    print("OK")


if __name__ == "__main__":
    main()
