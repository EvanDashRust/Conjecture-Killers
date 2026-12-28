"""Finite controls for connected_exterior and branch_pair_cost. No imported proofs."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations


def controls():
    count = Counter()
    for r in range(1, 10001):
        bound = -3 if r == 1 else 0 if r == 2 else 1 + 3*(r-1)//4
        assert 2*bound <= 3*(r-1)-2
    # Test occupied bands and power separation independently of geometry.
    for w in range(2, 121):
        for low in range(1, w):
            bands = []
            for j in range(1, 11):
                D = 1 << j
                a, b = D+1-low, 2*D-1-low-w
                if a > b:
                    continue
                assert D >= w+2 and a > 0
                assert b == 2*a-3-(w-low)
                if bands:
                    assert a - bands[-1][1] == w+2
                bands.append((a, b))
                count['bands'] += 1
    for k in (2, 3):
        for shifts in combinations_with_replacement(range(2, 15), k):
            if k == 3 and len(set(shifts)) > 1:
                continue
            powers = [1 << t for t in shifts]
            options = [1 << j for j in range(1, 18)
                       if abs((1 << j)-sum(powers)) < min(powers)]
            assert options == ([sum(powers)] if k == 2 and shifts[0] == shifts[1]
                               else [])
            count['power tests'] += 1
    print('integer controls', dict(count))


def graph_checks(n):
    vertices = tuple(range(n))
    es = list(combinations(vertices, 2))
    bit = {e: 1 << i for i, e in enumerate(es)}
    bit.update({(b, a): bit[a, b] for a, b in es})
    all_edges = (1 << len(es))-1
    stars = [sum(bit[v, u] for u in vertices if u != v) for v in vertices]

    def connected(g, missing=()):
        sites = set(vertices).difference(missing)
        known = {min(sites)}
        while True:
            new = known.union(v for v in sites-known if
                              any(g & bit[u, v] for u in known))
            if new == known:
                return new == sites
            known = new

    def spectra(g):
        def extend(path, v):
            out[len(path)-1] |= 1 << v
            for x in vertices:
                if x not in path and g & bit[v, x]:
                    extend(path+(x,), x)
        short, long = {}, {}
        for v in vertices:
            out = [0]*n
            extend((v,), v)
            for u in vertices:
                options = [k for k, b in enumerate(out) if b >> u & 1]
                short[v, u], long[v, u] = min(options), max(options)
        return short, long

    def parity(g):
        return sum(((g & s).bit_count() % 2) << x for x, s in enumerate(stars))

    def subsets(mask):
        s = mask
        while s:
            yield s
            s = (s-1) & mask

    def find_cycles():
        for k in range(3, n+1):
            for p in permutations(vertices, k):
                if min(p) == p[0] and p[1] < p[-1]:
                    yield sum(bit[x, y] for x, y in zip(p, p[1:]+p[:1]))

    circuits = list(find_cycles())
    squares = [c for c in circuits if c.bit_count() == 4]
    seen = set()
    counts = Counter()
    for L in range(all_edges+1):
        if L in seen or L.bit_count() < n-1:
            continue
        if any(L & c == c for c in squares) or not connected(L):
            continue
        E = [e for e in es if bit[e] & L]
        seen.update(sum(bit[p[i], p[j]] for i, j in E)
                    for p in permutations(vertices))
        counts['L'] += 1
        d, b = spectra(L)

        @lru_cache(None)
        def match(seq):
            if not seq:
                return 0
            x = seq[0]
            return min(d[x, y] + match(seq[1:j]+seq[j+1:])
                       for j, y in enumerate(seq[1:], 1))

        # For all multisets of at most eight red endpoints the minimum
        # required number of grey tokens gives the most stringent case.
        degree = [(L & s).bit_count() for s in stars]
        for size in range(1, 9):
            for red in combinations_with_replacement(vertices, size):
                loss = [max(3-degree[x]-red.count(x), 0) for x in vertices]
                for root in vertices:
                    t = size+sum(loss)-loss[root]
                    need = tuple(sorted(red + (root,)*(size % 2)))
                    W = match(need)-sum(b[root, x]-d[root, x] for x in red)
                    assert 2*W <= 3*(t-2+size % 2)
                    counts['branches'] += 1

        # Independently minimize over ALL edge subsets of each parity.
        best = {0: 0}
        for s in subsets(L):
            ends = parity(s)
            best[ends] = min(best.get(ends, n*n), s.bit_count())
        for F in subsets(all_edges ^ L):
            m = F.bit_count()
            if m < 2:
                continue
            G = L | F
            deg = [(G & s).bit_count() for s in stars]
            if min(deg) < 2 or deg.count(2) > 2:
                continue
            if any(not connected(G, [v]) for v in vertices):
                continue
            counts['G'] += 1
            used = [c & F for c in circuits if G & c == c]
            if any(s.bit_count() >= 3 for s in used):
                # Light ear splitting gives a three-link or larger obstruction.
                # At a minimum above two the count must actually equal three.
                assert 3 in {s.bit_count() for s in used}
                continue
            pairs = {s for s in used if s.bit_count() == 2}
            assert len(pairs) == m*(m-1)//2
            assert 2*best[parity(F)] < sum(b[e] for e in es if bit[e] & F)+3*m
            counts['joins'] += 1
            counts['largest F'] = max(counts['largest F'], m)
    print('order', n, dict(counts))
    return counts


if __name__ == '__main__':
    controls()
    rows = [graph_checks(n) for n in range(1, 7)]
    assert rows[-1]['largest F'] >= 4
    print('branch tests', sum(c['branches'] for c in rows))
    print('parity tests', sum(c['joins'] for c in rows))
