"""Physical tests for modulus four in the two-ended law.
A link is (left, right, number of physical edges). Only lengths
one, two (W), and four (WDW) are allowed.
"""
from itertools import combinations, permutations, product


def power(k):
    return k >= 4 and not (k & (k - 1))


def physical(n, links):
    g = [set() for _ in range(n)]
    d, w = set(), set()
    logical = set()
    for a, b, price in links:
        assert a != b and 0 <= a < n and 0 <= b < n
        assert price in (1, 2, 4) and frozenset((a, b)) not in logical
        logical.add(frozenset((a, b)))
        old = a
        for j in range(1, price):
            new = len(g)
            g.append({old})
            g[old].add(new)
            (d if j == 2 else w).add(new)
            old = new
        g[b].add(old)
        g[old].add(b)
    return g, d, w


def passes(system):
    """No forbidden path, turn, or cycle. The matrix of residues from
    the incoming positions to the outgoing positions must be additive.
    Singletons are used for genuine poles.
    """
    n, edges, left, right = system
    g, d, w = physical(n, edges)
    for v, row in enumerate(g):
        if len(w & row) > 2 or len(d & row) > 1 or (v in w and w & row):
            return False
    matrix = {}
    for start in range(len(g)):
        targets = set(right) if start in left else set()
        stack = [(start, 1 << start)]
        while stack:
            v, mask = stack.pop()
            length = mask.bit_count()-1
            if start in d and v in d and v != start and power(length+2):
                return False
            if start in g[v] and power(length+1):
                return False
            if v in targets:
                if matrix.setdefault((start, v), length % 4) != length % 4:
                    return False
            stack.extend((u, mask | (1 << u)) for u in g[v] if not mask >> u & 1)
    x, y = left[0], right[0]
    return all((matrix[a, b] + matrix[x, y] -
                matrix[x, b] - matrix[a, y]) % 4 == 0
               for a in left for b in right)


def ends():
    # Path of order two, or cycle of order at most five.
    for rung in (2, 4):
        for p, q in product((1, 2, 4), repeat=2):
            yield 3, ((0, 1, rung), (2, 0, p), (2, 1, q)), (2,), (0, 1)
    for k in range(3, 6):
        for lengths in product((2, 4), repeat=k):
            cycle = tuple((i, (i+1) % k, z) for i, z in enumerate(lengths))
            for degree in range(2, k+1):
                for neighbors in combinations(range(k), degree):
                    arms = tuple((k, i, 1) for i in neighbors)
                    for contacts in combinations(range(k), 2):
                        if len(set(contacts + neighbors)) == k:
                            yield k+1, cycle + arms, (k,), contacts


def middle():
    for rung in (2, 4):
        yield 2, ((0, 1, rung),), (0, 1), (0, 1)
    for k in (3, 4):
        for lengths in product((2, 4), repeat=k):
            cycle = tuple((i, (i+1) % k, z) for i, z in enumerate(lengths))
            for a in combinations(range(k), 2):
                for b in combinations(range(k), 2):
                    if len(set(a + b)) == k:
                        yield k, cycle, a, b


def canonical(system):
    # Only for middle bands. Try every permutation of at most four sites.
    n, edges, a, b = system
    def renumber(p):
        es = tuple(sorted((min(p[i], p[j]), max(p[i], p[j]), l)
                          for i, j, l in edges))
        return n, es, tuple(sorted(p[i] for i in a)), tuple(sorted(p[i] for i in b))
    return min(renumber(p) for p in permutations(range(n)))


def join(part, other, pattern):
    n, edges, left, old = part
    k, e2, ins, outs = other
    i, j, p, q = pattern
    seam = ((old[0], n+i, p), (old[1], n+j, q))
    return n+k, edges + seam + tuple((n+x, n+y, z) for x, y, z in e2), left, tuple(n+t for t in outs)


def choices(other):
    for i, j in permutations(other[2]):
        for p, q in product((1, 2, 4), repeat=2):
            yield (i, j, p, q)


def main():
    starts = [t for t in ends() if passes(t)]
    pieces = sorted({canonical(t) for t in middle() if passes(t)})
    print('open ends', len(starts), 'middle isomorphism types', len(pieces))
    assert starts and pieces
    for a in starts:
        for n, e, x, y in starts:
            z = n, e, y, x
            assert not any(passes(join(a, z, p)) for p in choices(z))
        for z in pieces:
            assert not any(passes(join(a, z, p)) for p in choices(z))
    print('no end extends to another end or one middle band')

    # Every contiguous subinterval must pass. Keep compatible
    # two-band transitions and test the whole longer intervals too.
    edges = [[] for _ in pieces]
    for i, a in enumerate(pieces):
        for j, b in enumerate(pieces):
            for p in choices(b):
                if passes(join(a, b, p)):
                    edges[i].append((j, p))
    front = list(enumerate(pieces))
    for length in range(2, 6):
        new = []
        for i, cur in front:
            for j, p in edges[i]:
                s = join(cur, pieces[j], p)
                if passes(s):
                    new.append((j, s))
        print('consecutive middles', length, 'lists', len(new))
        front = new
    assert not front
    print('PASS. All cycle tests used only true link lengths.')

    # Separate modulus-eight cap with two-site middle bands.
    # Use the previous literal insertion routine for the two-letter words.
    from check_odd_slot import System
    for k in (2, 3):
        g = System(2*k)
        for i in range(k):
            g.insert(2*i, 2*i+1, 'WDW')
        links = [(2*i+j, 2*i+j+2, (1, 3)) for i in range(k-1) for j in (0, 1)]
        total = sum(1 for _ in g.scan(links))
        print('eight: two-site middle bands', k, 'lists', total)
        if k == 3:
            assert not total


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
