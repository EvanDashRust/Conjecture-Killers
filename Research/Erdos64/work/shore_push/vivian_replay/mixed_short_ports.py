"""Exact local simple paths and cycles for the mixed short-cycle interface proof."""

from itertools import combinations


def from_paths(paths):
    size = max(v for path in paths for v in path) + 1
    g = [set() for _ in range(size)]
    for path in paths:
        for u, v in zip(path, path[1:]):
            g[u].add(v)
            g[v].add(u)
    return g


def graph6(word):
    n = ord(word[0]) - 63
    g = [set() for _ in range(n)]
    bits = ''.join(f'{ord(c)-63:06b}' for c in word[1:])
    i = 0
    for v in range(n):
        for u in range(v):
            if bits[i] == '1':
                g[u].add(v)
                g[v].add(u)
            i += 1
    return g


def paths(g, s, t):
    def visit(seq):
        if seq[-1] == t:
            yield seq
        else:
            for w in g[seq[-1]] - set(seq):
                yield from visit(seq + [w])
    return visit([s])


def lengths(g, s, t):
    return {len(p)-1 for p in paths(g, s, t)}


def cycles(g):
    for s, adj in enumerate(g):
        for t in adj:
            if t <= s:
                continue
            for seq in paths(g, t, s):
                if len(seq) > 2 and min(seq) == s and seq[0] < seq[-2]:
                    yield seq


def add_private_ear(g, u, v, size):
    for unused in range(size-1):
        w = len(g)
        g.append({u})
        g[u].add(w)
        u = w
    g[u].add(v)
    g[v].add(u)


def main():
    t = from_paths([[0,2,1], [0,3,4,1], [0,5,6,1]])
    for v in (3,4,5,6):
        assert lengths(t, 2, v) == {2,3,5,6}
    print('theta(2,3,3) short-arm middle to other ports:', sorted(lengths(t, 2, 3)))
    close = from_paths([[0,1,2,0], [0,4,3], [1,5,3], [2,6,3]])
    for u,v in combinations([4,5,6],2):
        assert lengths(close,u,v) == set(range(2,7))
    print('triangle with three subdivided spokes, every port pair:', sorted(lengths(close,4,5)))
    x = graph6('IhEM?S@@G')
    for u in (2,3):
        for v in (8,9):
            assert set(range(4,8)) <= lengths(x,u,v)
            assert min(lengths(x,u,v)) >= 3
    seams = {(2,3),(8,9)}
    for u,v in sorted(seams):
        outside_seam = lengths(x,u,v) - {1}
        expected = {5,6,8,9} if u == 2 else {4,5,6,8,9}
        assert outside_seam == expected
        print('X internal seam returns', (u,v), sorted(expected))
    nine = next(z for z in cycles(x) if len(z) == 9 and seams <=
                {tuple(sorted(pair)) for pair in zip(z,z[1:]+z[:1])})
    print('X nine-cycle through both seams:', nine)
    h = from_paths([[0,1,2,3,4,5,0]])
    t3 = from_paths([[0,2,3,1],[0,4,5,1],[0,6,7,1]])
    for name,model,seam_set,expected in [
        ('H',h,[(0,1),(2,3),(4,5)],{5,6,9,12,15}),
        ('theta',t3,[(2,3),(4,5),(6,7)],{5,6,9,12})]:
        old = len(model)
        for u,v in seam_set:
            add_private_ear(model,u,v,4)
        assert all(len(model[i]) == 3 for i in range(old))
        assert {len(z) for z in cycles(model)} == expected
        print(name,'with three true pentagons: native sites saturated, cycle lengths',sorted(expected))


if __name__ == '__main__':
    main()
