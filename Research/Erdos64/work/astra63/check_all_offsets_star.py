"""Finite threshold checks for all_offsets_star.md §§3-4.

The ordinary and special preliminary masks are tested in the separate
periodic control. Here arbitrary fixed threshold sites are also included.
The check scans actual candidate residues, not the probability bound.
"""
from random import Random


def trial(n, N, seed):
    rng = Random(seed)
    block = 4
    full = list(range(1, n + 1))
    theta = []
    for start in range(0, N, block):
        kind = rng.randrange(4)
        for _ in range(block):
            if kind == 0:
                theta.append(0)
            elif kind == 1:
                theta.append(n + 1)
            else:
                theta.append(rng.choice((0, n + 1, rng.choice(full), rng.choice(full))))
    for j in full:
        for c in range(-2, 3):
            theta[(256 * j + c - j) % N] = j
            theta[(-256 * j - c - j) % N] = j

    def allowed(a, i):
        return theta[(a - i) % N] <= i <= theta[(-a - i) % N]

    blocked = forced = backwards = 0
    for i in full:
        for j in range(i, n + 1):
            for d in range(-n, n + 1):
                witness = next((t for t in range(N)
                                if allowed(t, i) and allowed(-d - t, j)), None)
                if i != j and d == j - i:
                    assert witness is None
                    blocked += 1
                else:
                    assert witness is not None, (i, j, d)
                    forced += 1
                    if i != j and d == i - j:
                        assert i <= theta[(-witness - i) % N] <= j
                        backwards += 1
    return blocked, forced, backwards


if __name__ == "__main__":
    rows = [trial(n, 65536, 3112 + n) for n in (6, 9, 12, 15, 18)]
    print("original distances excluded, other offsets forced, reverse coincidences",
          *map(sum, zip(*rows)))
