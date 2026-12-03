"""Exact dyadic test for a directed complete bipartite layer of the A-pair projection."""

from itertools import permutations, product


def splits(size):
    # Color the used incidences by the two physical intermediate neighbors.
    return [s for s in product(range(2), repeat=size) if s[0] == 0 and
            max(s.count(0), s.count(1)) <= 2]


def circuits(a, b):
    for k in range(2, min(a, b) + 1):
        for left in permutations(range(a), k):
            if left[0] != min(left):
                continue
            for right in permutations(range(b), k):
                if right[0] > right[-1]:
                    continue
                yield (tuple((x, right[i-1], right[i]) for i, x in enumerate(left)),
                       tuple((y, left[i], left[(i+1) % k]) for i, y in enumerate(right)))


def scan(a, b):
    choices = tuple(circuits(a, b))
    free = total = 0
    witnesses = set()
    for left in product(splits(b), repeat=a):
        for right in product(splits(a), repeat=b):
            total += 1
            for xs, ys in choices:
                saved = sum(left[v][i] == left[v][j] for v, i, j in xs)
                saved += sum(right[v][i] == right[v][j] for v, i, j in ys)
                length = 6*len(xs) - 2*saved
                if length & (length - 1) == 0:
                    witnesses.add(length)
                    break
            else:
                free += 1
    return total, free, sorted(witnesses)


if __name__ == '__main__':
    for a, b in [(2, 3), (2, 4), (3, 3), (3, 4), (4, 4)]:
        print(a, b, scan(a, b))
