"""Independent topology and slot test for the armed two-terminal SP grammar.

Python 3.10+, standard library. The unspecified poles have no arm.
Every internal vertex of degree two has its own edge to one common apex.
The test only uses necessary conditions, valid even for active [1,3].
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product


@lru_cache(None)
def compatible(a, ks):
    # Fixed active subset of size a. S=sum(l-1)>=0 is the same in each row.
    if not a:
        return all(k & (k-1) for k in ks)
    if any(k-2*a < 3 for k in ks):
        return False
    # The preceding powers are S+h with k//2+1+a <= h <= k-1.
    if max(ks)//2+1+a <= min(ks)-1:
        return True
    # Otherwise two of the powers must differ. Their difference <= max(ks),
    # so the smaller power and hence S are at most max(ks).
    for s in range(max(ks)+1):
        if all((1 << ((s+k//2+a).bit_length())) <= s+k-1 for k in ks):
            return True
    return False


class Network:
    def __init__(self, chains):
        self.order = 2
        self.edges = []
        self.degrees = Counter()
        self.simple = True
        for chain in chains:
            x = 0
            for j, bead in enumerate(chain):
                y = self.site() if j+1 < len(chain) else 1
                if bead == 'E':
                    self.edge(x, y)
                elif bead == 'T':
                    self.triangle(x, y)
                elif bead == 'X':
                    u, a, b = self.site(), self.site(), self.site()
                    self.edge(x, u)
                    self.edge(u, y)
                    self.edge(x, a)
                    self.triangle(a, b)
                    self.edge(b, y)
                else:
                    raise ValueError(bead)
                x = y
        self.apex = self.site()
        for v in range(2, self.apex):
            assert self.degrees[v] >= 2
            if self.degrees[v] == 2:
                self.edge(v, self.apex)

    def site(self):
        v = self.order
        self.order += 1
        return v

    def edge(self, x, y):
        e = tuple(sorted((x, y)))
        if e in self.edges:
            self.simple = False
        self.edges.append(e)
        self.degrees[x] += 1
        self.degrees[y] += 1

    def triangle(self, x, y):
        v = self.site()
        self.edge(x, y)
        self.edge(x, v)
        self.edge(v, y)

    def cycles(self):
        adj = defaultdict(list)
        for i, (x, y) in enumerate(self.edges):
            adj[x].append((y, i))
            adj[y].append((x, i))
        for root in range(self.order):
            todo = [(root, frozenset([root]), 0)]
            while todo:
                v, used, edges = todo.pop()
                for w, i in adj[v]:
                    if w == root and len(used) >= 3:
                        yield edges | (1 << i)
                    elif w > root and w not in used:
                        todo.append((w, used | {w}, edges | (1 << i)))

    def survivors(self):
        if not self.simple:
            return []
        cycles = set(self.cycles())
        if any(c.bit_count() == 4 for c in cycles):
            return []
        eligible = (1 << len(self.edges)) - 1
        for c in cycles:
            if c.bit_count() == 3:
                eligible &= ~c
        def valid(a):
            rows = defaultdict(set)
            for c in cycles:
                rows[c & a].add(c.bit_count())
            return all(compatible(key.bit_count(), tuple(sorted(ks)))
                       for key, ks in rows.items())
        out = []
        current = eligible
        while True:
            if valid(current):
                out.append(current)
            if not current:
                return out
            current = (current-1) & eligible


def main():
    # In series concatenation every pair of touching E's contributes a
    # bivalent. The first forbidden prefix/suffix has an allowed interior.
    chains = ['E', 'EE', 'EEE']
    for bead in ('T', 'X', 'TET'):
        for left, right in product(('', 'E'), repeat=2):
            chains.append(left+bead+right)
    allowed = set(chains)
    assert len(allowed) == 15
    for w in sorted(allowed):
        valid = Network([w]).survivors()
        assert 0 in valid, w
        if w in ('X', 'TET'):
            assert valid == [0], (w, valid)
    blocked = 0
    for w in sorted(allowed):
        for x in "ETX":
            if w+x not in allowed:
                assert not Network([w+x]).survivors(), w+x
                blocked += 1
    print("serial words", len(allowed), "forbidden extensions", blocked)
    count = 0
    surviving = []
    for a, b in combinations_with_replacement(sorted(allowed), 2):
        count += 1
        valid = Network([a, b]).survivors()
        if valid:
            expected = [8, 0] if (a, b) == ('E', 'EE') else [0]
            assert valid == expected, (a, b, valid)
            surviving.append((a, b))
    print("parallel pairs", count, "possible", surviving)
    assert surviving == [('E', 'EE'), ('EE', 'ETE')]


if __name__ == "__main__":
    main()
