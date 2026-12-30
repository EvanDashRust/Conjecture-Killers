"""Finite interpolation controls. Integer bit masks represent binary vectors."""

from collections import Counter
from itertools import combinations, product


def q(x):
    return int(x.bit_count() % 4 in (1, 2))


def ranks(rows):
    basis = {}
    for r in rows:
        while r and r.bit_length() in basis:
            r ^= basis[r.bit_length()]
        if r:
            basis[r.bit_length()] = r
    return basis


def reduce_by(x, basis):
    for key in sorted(basis, reverse=True):
        if x & (1 << (key - 1)):
            x ^= basis[key]
    return x


def anf_degree(points):
    support = set(points)
    for bit in range(max(points, default=0).bit_length()):
        support.symmetric_difference_update(
            {x | (1 << bit) for x in support if not x >> bit & 1}
        )
    return max((m.bit_count() for m in support), default=-1)


def forbidden8(rows):
    # A choice of four distinct branch edges from distinct middle rows.
    for four in combinations(rows, 4):
        for pairs in product(*(list(combinations(row, 2)) for row in four)):
            if sorted(Counter(x for pair in pairs for x in pair).values()) == [2] * 4:
                return True
    return False


def systems(a):
    pairs = list(combinations(range(a), 2))
    triples = list(combinations(range(a), 3))

    def sub(rows, used, candidates):
        if rows:
            yield rows
        for j, m in enumerate(candidates):
            ps = set(combinations(m, 2))
            if ps & used:
                continue
            new = rows + [m]
            if not forbidden8(new):
                yield from sub(new, used | ps, candidates[j + 1 :])

    yield from sub([], set(), pairs + triples)


def pack(x, free):
    return sum(((x >> i) & 1) << j for j, i in enumerate(free))


def check(a, rows):
    d = [sum(i in row for row in rows) for i in range(a)]
    n = 0
    coords = []
    sizes = []
    for v in d:
        w = 2 if v <= 3 else v
        sizes.append(w)
        coords.append(
            [(x << n) for x in ((1, 2, 3) if w == 2 else [1 << i for i in range(w)])]
        )
        n += w
    row_labels = []
    I = [0] * a
    T = []
    for row in rows:
        V = [coords[v][I[v]] for v in row]
        for v in row:
            I[v] += 1
        row_labels.append(V[0])
        T.extend(V[0] ^ z for z in V[1:])
    edges = list(rows)
    for v in range(a):
        if d[v] < 3:
            for w in coords[v][d[v] :]:
                row_labels.append(w)
                edges.append((v,))
    basis = ranks(T)
    assert len(T) == len(basis)
    free = [i for i in range(n) if i + 1 not in basis]
    D = len(free)
    slack = 2 * a - len(T)
    assert D == slack + sum(x - 2 for x in sizes)

    def label(x):
        return pack(reduce_by(x, basis), free)

    labs = list(map(label, row_labels))
    codes = []
    for f in range(a):
        blocks = []
        r = 0
        for i, w in enumerate(sizes):
            blocks.append([x << r for x in range(1 << w) if i == f or not q(x)])
            r += w
        V = {
            x
            for x, n in Counter(label(sum(s)) for s in product(*blocks)).items()
            if n % 2
        }
        assert 0 in V
        assert anf_degree(V) <= slack - 2
        assert all((val in V) == (f in row) for val, row in zip(labs, edges))
        codes.append(sum(1 << i for i, e in enumerate(edges) if f in e))
        off = 0
        for i, w in enumerate(sizes):
            contact = (
                [j for j, e in enumerate(rows) if i in e and f in e] if f != i else []
            )
            pos = next(
                (
                    k
                    for k, j in enumerate(j for j, e in enumerate(rows) if i in e)
                    if j in contact
                ),
                None,
            )
            for x in range(1 << w):
                result = 1 if i == f else 1 ^ q(x)
                if pos is not None:
                    result = q(x) ^ q(x ^ (coords[i][pos] >> off))
                assert result == (label(x << off) in V)
            off += w
    assert len(ranks(codes)) == a
    return slack, max(d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for n in range(2, 6):
        hit = Counter(check(n, z) for z in systems(n))
        print(
            n,
            "labelled systems",
            sum(hit.values()),
            "slack and maximum degree",
            sorted(hit.items()),
        )
