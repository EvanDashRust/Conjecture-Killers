"""Independent finite exercises for band_prices, repeated_visits and short_quotient."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from random import Random


def cycle_support(n, es):
    # Find every even set without Gaussian elimination.
    rows = [0]
    for u, v in es:
        rows += [x ^ (1 << u) ^ (1 << v) for x in rows]
    space = {i for i, p in enumerate(rows) if not p}
    # Exhibit coordinates by building an arbitrary basis.
    vals = [0]
    for a in sorted(space):
        if a not in vals:
            vals.extend([x ^ a for x in vals])
    assert set(vals) == space and len(vals) == 1 << (len(es)-n+1)
    return vals


@lru_cache(None)
def audit_forms(size, forms):
    # A missing character: directly seek the shortest list of odd words
    # with empty intersection. No matroid partition algorithm is used.
    c = Counter()
    for s in range(1, size):
        if s in forms:
            continue
        w = [sum(((x & v).bit_count() % 2) << j for j, v in enumerate(forms))
             for x in range(size) if (s & x).bit_count() % 2]
        short = min(w, default=0)
        assert short > 0
        residual = sorted({a & b for a, b in combinations(w, 2)})
        if 0 in residual:
            c[2] += 1
        else:
            assert any(not a & b for a in residual for b in w)
            c[3] += 1
    return c


def connected(n, es):
    hit = {0}
    while True:
        bigger = hit.union(w for e in es if not hit.isdisjoint(e) for w in e)
        if hit == bigger:
            return len(hit) == n
        hit = bigger


def supports():
    c = Counter()
    rnd = Random(640477)
    for n in range(1, 5):
        complete = list(combinations_with_replacement(range(n), 2))
        for m in range(max(1, n-1), 7):
            for es in combinations_with_replacement(complete, m):
                if not connected(n, es):
                    continue
                test_support(n, es, c)
    for _ in range(200):
        n = rnd.randint(3, 9)
        es = [(i, rnd.randrange(i)) for i in range(1, n)]
        es += [(rnd.randrange(n), rnd.randrange(n)) for _ in range(6)]
        test_support(n, es, c)
    assert c[2] and c[3]
    print('supports and counts of shortest direction lists', dict(c))


def test_support(n, es, c):
    vals = cycle_support(n, es)
    forms = [sum(((vals[1 << j] >> i) & 1) << j
                 for j in range(len(vals).bit_length()-1)) for i in range(len(es))]
    simple = [a for a in vals[1:] if not any(
        b != a and b & a == b for b in vals[1:])]
    for v in set(forms) - {0}:
        section = [a for a in simple if a >> forms.index(v) & 1]
        target = sum(1 << i for i, t in enumerate(forms) if t == v)
        assert any(a & b == target for a in section for b in section)
    c['graphs'] += 1
    c.update(audit_forms(len(vals), tuple(sorted(set(forms)-{0}))))


def rounding():
    # Completely enumerate the residue box on the six distinct coordinates
    # in three bits. Low bits are allowed to be zero, relaxing the price test.
    n, M = 4, 8
    es = list(combinations(range(n), 2))
    words = [[i for i in range(len(es)) if a >> i & 1]
             for a in cycle_support(n, es)[1:]]
    assert sorted(map(len, words)) == [3]*4 + [4]*3
    ok = fail = sharp = 0
    for prices in product(range(M), repeat=6):
        eps = [(-sum(prices[j] for j in word)) % M for word in words]
        if max(eps) > M//4:
            continue
        rel = sum(x if len(word) == 3 else -x for word, x in zip(words, eps))
        if max(eps) < M//4:
            assert rel == 0
            ok += 1
        elif rel:
            assert rel == M
            fail += 1
        else:
            sharp += 1
    assert ok and fail
    print('K4 residuals below P/4, at boundary additive, at boundary failing',
          ok, sharp, fail)
    for j in range(6, 61):
        P = 1 << j
        residues = [(-k*(P//4-1)) % P for k in (3, 4)]
        assert min(residues) > 0 and 4*residues[0] - 3*residues[1] == P


def four_crossings():
    # Two different light quartet trees. A turn is six unit edges on
    # each side of its two leaves, plus possibly the central edge.
    G = []
    for x in range(4):
        G += [(x, 4+x, 0, True)]
        G += [(x, 8+x//2, 6, False)]
        G += [(4+x, 10+x%2, 6, False)]
    G += [(8, 9, 1, False), (10, 11, 1, False)]
    circuits = []
    for mask in range(1, 1 << len(G)):
        deg = Counter()
        links = light = 0
        nbr = {}
        for i, (u, v, w, heavy) in enumerate(G):
            if mask >> i & 1:
                deg[u] += 1
                deg[v] += 1
                nbr.setdefault(u, set()).add(v)
                nbr.setdefault(v, set()).add(u)
                links += heavy
                light += w
        if set(deg.values()) != {2}:
            continue
        reach = {min(nbr)}
        for _ in nbr:
            reach |= set().union(*(nbr[x] for x in reach))
        if len(reach) == len(nbr):
            circuits.append((links, light))
    assert sorted(k for k, _ in circuits) == [2]*6 + [4]
    for j in range(11, 51):
        P = 1 << j
        lo, hi = P-8, 2*(P-8)+1
        assert hi-lo >= 24*2*13
        for k, w in circuits:
            bot, top = k*lo+w, k*hi+w
            D = 1 << (bot.bit_length()-1)
            assert D == k*P and D < bot <= top < 2*D
    print('quartet lifts with unit costs', sorted(circuits))


def split_tests():
    possible = 0
    for n in range(5, 17):
        # All occupied subsets of a K-grid. In a connected subset of at
        # least four sites, one can take two disjoint short arcs in order.
        for mask in range(1 << n):
            if mask.bit_count() < 4:
                continue
            starts = [i for i in range(n) if mask >> i & 1 and
                      not mask >> ((i-1) % n) & 1]
            if len(starts) > 1:
                continue
            assert any(all(mask >> ((a+i) % n) & 1 for i in range(4))
                       and ((a+2)-a) % n not in {1, n-1} for a in range(n))
            possible += 1
    powers = 0
    for j in range(2, 61):
        for i in range(j-1):
            D, K = 1 << j, 1 << i
            assert (D-K) & (D-K-1)
            assert 2*K % (D+K) not in {K, D}
            powers += 1
    print('four consecutive visits and split powers', possible, powers)


if __name__ == '__main__':
    assert __debug__
    supports()
    rounding()
    four_crossings()
    split_tests()
