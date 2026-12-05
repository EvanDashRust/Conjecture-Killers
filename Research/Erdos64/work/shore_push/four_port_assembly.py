"""Check all assemblies of the three- and four-foot bodies by actual simple cycles."""

from collections import Counter
from itertools import combinations
from math import gcd
from three_cut_substitution import cycles
from two_marked_edge_lengths import three_connected
from four_foot_transfer_bodies import adjacency


def templates():
    stars = [[(t, 4) for t in leaves] for leaves in combinations(range(4), 3)]
    stars.append([(t, 4) for t in range(4)])
    for mate in (1, 2, 3):
        stars.append([(0, 4), (mate, 4), (4, 5)]
                     + [(t, 5) for t in range(1, 4) if t != mate])
    return stars


def assemble(mask, types):
    """Common-neighbor footprints are necessary for square-freeness."""
    edges, used = [], set()
    next_site = 4
    for i, template in enumerate(types):
        if not mask & (1 << i):
            continue
        internals = sorted({v for edge in template for v in edge if v >= 4})
        labels = {v: next_site + j for j, v in enumerate(internals)}
        for v in internals:
            feet = [a for a, b in template if a < 4 and b == v]
            footprint = set(combinations(sorted(feet), 2))
            if footprint & used:
                return None
            used |= footprint
        edges.extend((labels.get(a, a), labels.get(b, b)) for a, b in template)
        next_site += len(internals)
    return next_site, edges


def check():
    supplies = ((0, 1), (0, 3), (2, 1), (2, 3))
    marks = {(0, 2), (1, 3)}
    types = templates()
    results = Counter()
    for mask in range(1 << len(types)):
        configuration = assemble(mask, types)
        if configuration is None:
            continue
        n, body = configuration
        for menu in range(16):
            physical = body + [edge for i, edge in enumerate(supplies) if menu & (1 << i)]
            cap = adjacency(n, physical + list(marks))
            if min(row.bit_count() for row in cap) < 3 or not three_connected(cap):
                continue
            ring_lengths, internal = set(), set()
            for walk in cycles(cap, 0):
                rim = {tuple(sorted(edge)) for edge in zip(walk, walk[1:] + walk[:1])}
                if marks <= rim:
                    ring_lengths.add(len(walk))
                if not marks & rim:
                    internal.add(len(walk))
            if 4 in internal or 8 in internal:
                results['physical C4 or C8'] += 1
                continue
            assert ring_lengths
            change = gcd(*(length - min(ring_lengths) for length in ring_lengths))
            results['gcd ' + str(change)] += 1
            assert change in (1, 2), (mask, menu, ring_lengths, internal)
    return results


if __name__ == '__main__':
    print('all labelled footprint-compatible body subsets and 16 bare-edge masks',
          sorted(check().items()))
