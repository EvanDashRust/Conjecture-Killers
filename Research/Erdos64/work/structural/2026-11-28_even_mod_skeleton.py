"""Even circuit conditions on edge-length residues of a subdivided clique."""
from collections import Counter
from itertools import combinations, permutations
from sys import argv


def add(a, b, c, d):
    return ((a & ~(c | d)) | (c & ~(a | b)) | (b & d),
            (b & ~(c | d)) | (d & ~(a | b)) | (a & c))


def run(n):
    edges = list(combinations(range(n), 2))
    m = len(edges)
    e = {edge: 1 << k for k, edge in enumerate(edges)}
    cycles = []
    for size in range(3, n + 1):
        for vertices in combinations(range(n), size):
            for order in permutations(vertices[1:]):
                if order[0] > order[-1]:
                    continue
                cycle = (vertices[0],) + order
                cycles.append(sum(e[tuple(sorted((u, v)))] for u, v in zip(cycle, cycle[1:] + cycle[:1])))

    dist = Counter()
    max_support = 0
    exemplar = None
    for parity in range(1 << (m - n + 1)):
        p = parity << (n - 1)
        basis = [None] * m

        def reduce(a, b):
            while a | b:
                k = (a | b) & -(a | b)
                row = basis[k.bit_length() - 1]
                if row is None:
                    break
                c, d = row
                if a & k:
                    c, d = d, c
                a, b = add(a, b, c, d)
            return a, b

        rank = 0
        for cyc in cycles:
            if (p & cyc).bit_count() & 1:
                continue
            a, b = reduce(cyc, 0)
            if a | b:
                pivot = (a | b) & -(a | b)
                basis[pivot.bit_length() - 1] = (a, b) if a & pivot else (b, a)
                rank += 1
                if rank == m:
                    break
        support = [uv for k, uv in enumerate(edges) if any(reduce(1 << k, 0))]
        count = len(support)
        dist[(m - rank, count)] += 1
        if count > max_support:
            max_support = count
            exemplar = p, support
    return dict(dist), max_support, exemplar


if __name__ == '__main__':
    for ns in argv[1:]:
        print(ns, run(int(ns)), flush=True)
