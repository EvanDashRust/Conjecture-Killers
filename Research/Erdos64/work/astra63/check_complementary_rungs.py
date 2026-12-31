"""Replay the paired traversal determinant. Python standard library."""
from itertools import permutations
from collections import Counter


def passes(rows, subset):
    pivots = {}
    for i, row in enumerate(rows):
        if not (subset >> i) & 1:
            continue
        row &= subset
        if not row.bit_count() % 2:
            row |= 1 << i
        while row:
            j = row.bit_length()
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
        else:
            return False
    return True


def system(p, q):
    # Unpaired end positions stay open. No wrap edge needed for connectivity.
    a = dict()
    for rail, k in ((p, 1), (q, 0)):
        for i in range(k, len(p)-1, 2):
            x, y = rail[i:i+2]
            a.setdefault(x, []).append(y)
            a.setdefault(y, []).append(x)
    seen = {p[0]}
    stack = list(seen)
    while stack:
        for y in a.get(stack.pop(), ()):
            if y not in seen:
                stack.append(y)
                seen.add(y)
    return len(seen) == len(p)


def rows(perm):
    return tuple(sum(1 << j for j in range(len(perm))
                     if (i-j)*(perm[i]-perm[j]) < 0)
                 for i in range(len(perm)))


def product(a, b):
    out = set()
    for i in a:
        for j in b:
            if i & j == 0:
                out.symmetric_difference_update({i | j})
    return out


def der(a, bit):
    return {s ^ bit for s in a if s & bit}


def identities(g):
    n = len(g)
    accum = {s for s in range(1 << n) if passes(g, s)}
    e = {s for s in accum if s.bit_count() % 2 == 0}
    o = accum ^ e
    u = product(e, o)
    rebuild = {0}
    for mask in u:
        rebuild = product(rebuild, {0, mask})
    assert accum == rebuild
    for i in range(n):
        b = 1 << i
        assert product(accum, der(accum, b)) == ({b} ^ der(u, b))
        assert {s ^ b for s in e} == product(u, {s ^ b for s in o})
    return accum


def main():
    total = tested = 0
    for n in range(1, 9):
        p = tuple(range(n))
        counts = Counter()
        for q in permutations(p):
            g = rows(q)
            # q and q inverse yield isomorphic inversion graphs
            a, b = system(p, q), system(q, p)
            assert passes(g, (1 << n)-1) == (a and b)
            total += 1
            counts[int(a)+int(b)] += 1
            if n <= 6:
                identities(g)
                tested += 1
        print(n, "neither, one, both", counts[0], counts[1], counts[2])
    print("traversal cases", total, "polynomial cases", tested)
    g = (98, 65, 72, 84, 72, 65, 63)
    graph = rows((2, 3, 1, 5, 6, 4, 0))
    ren = (1, 5, 0, 2, 4, 3, 6)
    assert all(sum(1 << ren[j] for j in range(7) if mask >> j & 1)
               == g[ren[i]] for i, mask in enumerate(graph))
    good = identities(g)
    assert not any((127 ^ s) in good for s in good)
    assert max(map(int.bit_count, good)) == 4
    print("two three-vertex paths plus universal site, max 4, no partition")


if __name__ == "__main__":
    main()
