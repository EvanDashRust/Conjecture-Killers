"""Finite checks for contact_entries.md. Python 3.10+, no third-party packages."""
from collections import Counter
from itertools import product
from math import gcd
from check_odd_slot import System, bands, WORDS


def lengths(graph, root, target):
    """Iterative search, independent of the price recursion in check_odd_slot."""
    stack = [(root, 1 << root)]
    result = set()
    while stack:
        here, used = stack.pop()
        if here == target:
            result.add(used.bit_count() - 1)
        else:
            for v in graph[here]:
                if not (used >> v) & 1:
                    stack.append((v, used | (1 << v)))
    return result


def passes(graph, v, u, w):
    main = lengths(graph, v, u)
    g = gcd(*(p - min(main) for p in main))
    if not g:
        return 0, False
    for start in (v, u):
        vals = lengths(graph, start, w)
        shifts = {(p - min(vals)) % g for p in vals}
        hits = {(a+b) % g for a in shifts for b in shifts}
        if all(2*i % g in hits for i in range(g)):
            return g, True
    return g, False


def check(graph, marks, poles, across=False):
    out = Counter()
    for v in (k for k, c in enumerate(marks) if c == 'D'):
        for w in (k for k, c in enumerate(marks) if c == 'W'):
            for u in set(poles) | {k for k, c in enumerate(marks) if c != 'W'}:
                if v == u:
                    continue
                g, ok = passes(graph, v, u, w)
                if across and (u-v) % 6 == 3:
                    assert not ok and g == 0 and lengths(graph, v, u) == {3}
                else:
                    assert ok, (graph, marks, v, u, w, g)
                out[g] += 1
    return out


def cycles():
    for n, b in ((5, 1), (6, 3)):
        graph = [{(i+1) % n, (i-1) % n} for i in range(n)]
        signs = []
        counts = Counter()
        for a1, a2 in product(WORDS[b], WORDS[n-b]):
            m = '.' + a1 + '.' + a2
            if any(m[i] == m[(i+2) % n] == 'D' for i in range(n)):
                continue
            signs.append(m)
            counts.update(check(graph, m, (0, b), n == 6))
            if n == 6:
                # A private return from 0 to 3 with all its open
                # positions counted as potential entries.
                for r in range(1, 19):
                    aug = [set(T) for T in graph] + [set() for _ in range(r-1)]
                    path = [0] + list(range(6, len(aug))) + [3]
                    for s, t in zip(path, path[1:]):
                        aug[s].add(t)
                        aug[t].add(s)
                    assert 0 not in check(aug, m, {0, 3} | set(path))
        print('cycle', n, 'patterns', signs, 'gcd counts', sorted(counts.items()))
    print('six-cycle closures passed at all 18 tested exterior lengths')


def closed_bands():
    saved = System.certificate
    table = Counter()
    def with_entries(self, a, b):
        out = saved(self, a, b)
        table.update(check(self.g, self.letter, (a, b)))
        return out
    System.certificate = with_entries
    try:
        for k in (1, 2):
            table.clear()
            patterns = list(bands(3, k, True))
            assert len(patterns) == (8 if k == 1 else 4)
            print('bands', k, 'patterns', len(patterns), 'gcd counts', sorted(table.items()))
    finally:
        System.certificate = saved


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    cycles()
    closed_bands()
