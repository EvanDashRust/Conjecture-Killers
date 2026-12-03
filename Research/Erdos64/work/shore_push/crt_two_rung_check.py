"""Check every actual rectangle in the 3,375-by-3,375 CRT matching."""

from collections import Counter
from itertools import combinations


def main():
    n = 3375
    permutation = [(1999 * x + 1) % n for x in range(n)]
    assert sorted(permutation) == list(range(n))
    dyadics = {1 << k for k in range(2, (2 * n).bit_length())}
    hits = Counter()
    pairs = 0
    for x, y in combinations(range(n), 2):
        rectangle = 2 + (y - x) + abs(permutation[y] - permutation[x])
        if rectangle in dyadics:
            hits[rectangle] += 1
        pairs += 1
    assert not hits
    print(f"{pairs} physical rectangles, no length in {sorted(dyadics)}")

    jump = pow(1999, -1, n)
    starts = [0, 1, jump + 1, jump]
    corners = [(i, permutation[i]) for i in starts]
    assert len(set(starts)) == 4
    assert starts[1] - starts[0] == starts[2] - starts[3] == 1
    assert abs(corners[1][1] - corners[2][1]) == 1
    assert abs(corners[3][1] - corners[0][1]) == 1
    print(f"Physical eight-cycle has rungs {corners}, in traversal order.")


if __name__ == "__main__":
    main()
