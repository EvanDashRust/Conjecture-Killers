"""Literal cycle checks for the adjacent-rung argument. Run from the repository root."""
import json
from itertools import combinations, permutations
from pathlib import Path


def segment(a, b):
    step = 1 if a <= b else -1
    return list(range(a, b + step, step))


def check_cycle(p, walk):
    n = len(p)
    assert len(walk) >= 4 and len(walk) == len(set(walk))
    for a, b in zip(walk, walk[1:] + walk[:1]):
        if (a < n) == (b < n):
            assert abs(a - b) == 1
        else:
            top, bottom = sorted((a, b))
            assert p[top] == bottom - n


def count_thetas(p):
    n = len(p)
    inverse = [0] * n
    for x, y in enumerate(p):
        inverse[y] = x
    count = 0
    for u in range(n - 1):
        i, k = sorted(inverse[u:u+2])
        for h in range(1, (k - i - 2) // 2 + 1):
            j, t = next((j, j + s) for s in (h, h+1) for j in range(i+1, k-s)
                        if (p[j] < u) == (p[j+s] < u))
            ear = segment(n+p[t], n+p[j])
            first = segment(j, t) + ear
            second = segment(j, i) + segment(n+p[i], n+p[k]) + segment(k, t) + ear
            check_cycle(p, first)
            check_cycle(p, second)
            assert len(second) - len(first) == k - i + 3 - 2*(t-j)
            count += 1
    return count


def four_rungs(p, xs):
    """Trace the two sorted interval pairings, then independently check the result."""
    n = len(p)
    x = sorted(xs)
    y = sorted(p[a] for a in xs)
    inverse = {p[a]: a for a in xs}
    walk = []
    cur = x[0]
    while cur not in walk:
        t = x[x.index(cur) ^ 1]
        walk.extend(segment(cur, t))
        v = y[y.index(p[t]) ^ 1]
        walk.extend(segment(n+p[t], n+v))
        cur = inverse[v]
    assert cur == x[0] and all(a in walk for a in xs)
    check_cycle(p, walk)
    return len(walk)


if __name__ == "__main__":
    total = sum(count_thetas(p) for p in permutations(range(8)))
    matches = json.loads(Path(__file__).with_name("central_gap_chords.json").read_text())["mates"]
    girth11 = [y - len(matches) for y in matches]
    cases = [(girth11, [35, 38, 43], 51, 32),
             ([pow(5, i, 2017)-1 for i in range(2016)], [1051, 1059, 1067], 1253, 256)]
    witnesses = []
    for p, triad, outside, target in cases:
        intrinsic_gap = min(abs(abs(p[a]-p[b]) - (b-a)) for a, b in combinations(triad, 2))
        lengths = [abs(outside-x) + abs(p[outside]-p[x]) + 2 for x in triad]
        attained = four_rungs(p, [*triad, outside])
        assert intrinsic_gap > 4 and 1 in [abs(attained-ell) for ell in lengths]
        assert attained == target
        witnesses.append(dict(triad=[(x,p[x]) for x in triad], outside=(outside,p[outside]),
                              minimum_discrepancy=intrinsic_gap, rectangle_lengths=lengths, cycle=attained))
    print(json.dumps(dict(permutations=40320, literal_theta_pairs=total, mixed_examples=witnesses),indent=2))
