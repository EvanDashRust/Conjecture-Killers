"""Exact turn sums for heptagons and disjoint length-three connectors."""

from itertools import combinations_with_replacement


def physical_lengths(triangles, distances):
    heptagons = len(distances)
    assert 0 <= heptagons <= triangles
    # The remaining logical links each traverse two matched exterior sites.
    seam_cost = 2 * heptagons + 3 * (triangles - heptagons)
    lengths = {seam_cost + triangles + t for t in range(triangles + 1)}
    for d in distances:
        lengths = {c + a for c in lengths for a in (d, 7 - d)}
    return sorted(lengths)


def powers(lengths):
    return [c for c in lengths if c >= 4 and c & (c - 1) == 0]


if __name__ == '__main__':
    for d in (1, 2, 3):
        lengths = physical_lengths(1, (d,))
        print('two parallel heptagon spokes', d, powers(lengths))
        assert powers(lengths)
    failures = []
    for h in (4, 8, 16, 32):
        for c in range(h // 2 + 1):
            for ds in combinations_with_replacement((1, 2, 3), c):
                t = h - c
                lengths = physical_lengths(t, ds)
                if not powers(lengths):
                    failures.append((h, t, ds, lengths))
                if h == 4 and t == c:
                    print('alternating logical square', ds, powers(lengths))
                if h >= 8:
                    assert 4 * h in lengths
    print('missing turns for the mixed four/eight/sixteen/thirty-two test:', failures)
    assert failures == [(4, 3, (1,), [12, 13, 14, 15, 17, 18, 19, 20])]
