"""Second certificate for G42 using adjacency and odd tip components only."""
from collections import Counter
from check_uniform_obstruction import F


def graph():
    A = [0]*42
    E = [list(map(int, a.split('-'))) for a in F.split()]
    for i, j in E+[(21+u, 21+v) for u, v in E]+[(p, p+21) for p in range(18, 21)]:
        assert not (A[i] >> j & 1) and i != j
        A[i] |= 1 << j
        A[j] |= 1 << i
    assert all(x.bit_count() == 3 for x in A)
    return A


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length()-1
        x ^= b


def neighborhood(A, x):
    y = 0
    for i in bits(x):
        y |= A[i]
    return y


def two(A):
    basis = {}
    null = [0]
    for i, row in enumerate(A):
        z = 1 << i
        while row:
            j = row & -row
            if j not in basis:
                basis[j] = row, z
                break
            r, w = basis[j]
            row ^= r
            z ^= w
        if not row:
            null.extend([x ^ z for x in null])
    tested = 0
    for target in [0]+[1 << i for i in range(42)]:
        row, x = target, 0
        while row:
            j = row & -row
            if j not in basis:
                break
            r, w = basis[j]
            row ^= r
            x ^= w
        if not row:
            for n in null:
                s = x ^ n
                if not s:
                    continue
                y = 0
                for i in bits(s):
                    y ^= A[i]
                assert y == target and neighborhood(A, s) & s
                tested += 1
    print('length two, rank', len(basis), 'nonempty candidates', tested,
          'independent 0')


def odd(A, R, B):
    # Two distinct tips are adjacent if some midpoint is available.
    # Compute components directly by two-step expansion.
    cnt = 0
    while B:
        C = B & -B
        new = C
        while new:
            M = neighborhood(A, new) & ~R
            new = neighborhood(A, M) & B & ~C
            C |= new
        cnt += C.bit_count() % 2
        B ^= C
    return cnt


def four(A):
    allsites = (1 << 42)-1
    counts = Counter()
    separable = [allsites & ~(neighborhood(A, z) | z) for z in A]

    def grow(V, roots, tips, r):
        if roots.bit_count() == r:
            assert tips.bit_count() == 3*r-r%2 and not roots & tips
            k = odd(A, roots | tips, tips)
            assert k
            counts[r, k] += 1
            return
        while V.bit_count()+roots.bit_count() >= r:
            i = V & -V
            V ^= i
            v = i.bit_length()-1
            grow(V & separable[v], roots | i, tips | A[v], r)

    for r in [4, 6]:
        grow(allsites, 0, 0, r)
    for r in [5, 7]:
        for v in range(42):
            for w in bits(A[v]):
                B = A[v] ^ (1 << w)
                # Full stars cannot meet the retained partial star,
                # including at its center. The omitted neighbor itself
                # cannot be another full branch.
                V = allsites & ~((1 << v) | A[v] | neighborhood(A, B))
                grow(V, 1 << v, B, r)
    for r in range(4, 8):
        row = {k: n for (s, k), n in sorted(counts.items()) if s == r}
        print('length four, branches', r, 'systems', sum(row.values()),
              'by odd component count', row)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    G = graph()
    two(G)
    four(G)
