"""Check the six-site surgery and exhaust possible smaller port-preserving donors.

The distinct ports are labeled 0,1,2. The two exterior incidences under
comparison cannot be adjacent inside a donor if the removed piece requires
distance >=2 on all pairs.
"""

from collections import Counter
from itertools import combinations
from critical_tile_doubling import spectrum


def enumerate_donors(n, long_pairs):
    possible = [(i, j) for i, j in combinations(range(n), 2) if not (i < 3 and j < 3)]
    counts = Counter()
    for mask in range(1 << len(possible)):
        neighbors = [0] * n
        for bit, (i, j) in enumerate(possible):
            if mask & (1 << bit):
                neighbors[i] |= 1 << j
                neighbors[j] |= 1 << i
        degrees = [s.bit_count() + (i < 3) for i, s in enumerate(neighbors)]
        if min(degrees) < 2 or degrees.count(2) > 1:
            continue
        if any((neighbors[i] & neighbors[j]).bit_count() >= 2
               for i, j in combinations(range(n), 2)):
            continue
        counts["degree and square tests"] += 1
        if all(not neighbors[i] & neighbors[j] for i, j in long_pairs):
            counts["also long-pair tests"] += 1
    return counts


def check():
    graph = [[1, 2, 3], [0, 2, 5], [0, 1], [0, 4], [3, 5], [4, 1]]
    for s, t in combinations((2, 3, 5), 2):
        print(f"six-site ports {s},{t}:", spectrum(graph, s, t))
    for max_n, long_pairs in [(6, [(1, 2)]), (7, [(0, 1), (0, 2)])]:
        counts = Counter()
        for n in range(3, max_n + 1):
            counts.update(enumerate_donors(n, long_pairs))
        print("through order", max_n, "long pairs", long_pairs, dict(counts))
        assert counts["also long-pair tests"] == 0


if __name__ == "__main__":
    check()

