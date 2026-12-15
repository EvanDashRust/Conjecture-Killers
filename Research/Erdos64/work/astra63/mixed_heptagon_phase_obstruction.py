"""Generate the base with identity-gain plants for the mixed heptagon phase obstruction."""

from hashlib import sha256
from itertools import chain
import sys


def make_base(limit):
    stride = 6 * ((limit + 10) // 6)
    large_power = 4
    while large_power <= 3 * stride:
        large_power *= 2
    marker_left = 8 * stride
    marker_right = marker_left + large_power - 3
    ring = 24 * ((marker_right + 2 * stride + 23) // 24) + 4
    uncovered = ring + 14
    assert uncovered % 3 == 0
    edges = {}

    def insert(u, v, label=0):
        e = tuple(sorted((u, v)))
        assert u != v and e not in edges
        edges[e] = label

    def polygon(start, count):
        for i in range(count):
            insert(start + i, start + (i + 1) % count)

    polygon(0, ring)
    polygon(ring, 7)
    polygon(ring + 7, 7)
    for start in range(uncovered, 2 * uncovered, 3):
        polygon(start, 3)

    unused_sites = set(range(uncovered))
    unused_corners = set(range(uncovered, 2 * uncovered))

    def identity_seam(u, corner):
        unused_sites.remove(u)
        unused_corners.remove(corner)
        insert(u, corner)

    starts = (0, 2 * stride, 4 * stride + 1, 6 * stride + 1)
    for i in range(2):
        x, y = starts[2 * i:2 * i + 2]
        assert x % 2 == y % 2 == i
        hept = ring + 7 * i
        a, c, b = range(uncovered + 9 * i, uncovered + 9 * i + 9, 3)
        for u, corner in [(x, a), (hept, a + 1), (x + 1, c),
                          (y, c + 1), (y + 1, b), (hept + 1, b + 1)]:
            identity_seam(u, corner)
    # The separate long witness uses two spokes and one true triangle edge.
    assert marker_right - marker_left + 3 == large_power
    assert ring % 8 == 4 and ring > 4
    identity_seam(marker_left, uncovered + 18)
    identity_seam(marker_right, uncovered + 19)
    assert len(unused_sites) == len(unused_corners)
    for label, pair in enumerate(zip(sorted(unused_sites), sorted(unused_corners)), 1):
        insert(*pair, label)
    degrees = [0] * (2 * uncovered)
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
    assert set(degrees) == {3}
    return edges, 2 * uncovered, starts, large_power


def neutral_cycle_lengths(edges, n, limit):
    adj = [set() for _ in range(n)]
    for (u, v), word in edges.items():
        if word == 0:
            adj[u].add(v)
            adj[v].add(u)
    lengths = set()
    # Every component with no vertex of degree >2 is itself a fresh triangle.
    # Cycles of length <=limit that use only neutral degree-two sites can
    # also be visited from their smallest site; enumerate all roots here.
    for root, neighbors in enumerate(adj):
        for first in neighbors:
            if first <= root:
                continue
            active = [(first, frozenset({root, first}))]
            while active:
                u, seen = active.pop()
                if root in adj[u] and len(seen) > 2:
                    lengths.add(len(seen))
                if len(seen) < limit:
                    active.extend((v, seen | {v}) for v in adj[u] if v > root and v not in seen)
    return sorted(lengths)


if __name__ == '__main__':
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    assert limit >= 4
    edges, n, starts, large_power = make_base(limit)
    encoded = ''.join(f'{u} {v} {label}\n' for (u, v), label in sorted(edges.items()))
    print('threshold', limit, 'base order', n, 'base edges', len(edges))
    print('base simple cubic, added generators', max(edges.values()))
    print('base edge-label SHA256', sha256(encoded.encode()).hexdigest())
    print('even-ring dimer starts by forced phase:', starts[:2], starts[2:])
    print('explicit larger dyadic retained through a marked triangle:', large_power)
    actual = neutral_cycle_lengths(edges, n, limit)
    expected = sorted(x for x in chain((3, 7), range(12, 16), range(17, 21)) if x <= limit)
    assert actual == expected
    assert all(x < 4 or (x & (x - 1)) != 0 for x in actual)
    print('identity-edge simple cycle lengths through threshold:', actual)
