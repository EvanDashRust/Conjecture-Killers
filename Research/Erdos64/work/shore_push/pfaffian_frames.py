"""Exact residue tests for physical cycles in a punctured odd K3,3 frame."""
from collections import Counter
from itertools import combinations, product
import sys
from odd_toggle import circuits


def heawood():
    adj = [set() for _ in range(14)]
    for x in range(7):
        for shift in (0, 1, 3):
            y = 7 + (x + shift) % 7
            adj[x].add(y)
            adj[y].add(x)
    _, cycles = circuits(adj)
    octagons = [s for edges, s in cycles.items() if edges.bit_count() == 8]
    counts = Counter(sum(not mask & (1 << x | 1 << y) for mask in octagons)
                     for x, y in combinations(range(14), 2))
    assert len(octagons) == 21 and set(counts) == {3, 5} and sum(counts.values()) == 91
    print('Heawood octagons avoiding a pair', dict(counts))


def forms(x_exposed, y_exposed):
    # All nine reference strands have length three. 0 and 3 are their cap centers.
    adj = [set() for _ in range(24)]
    middle_links, xp, yp = [], [], []
    def join(a, b):
        adj[a].add(b)
        adj[b].add(a)
    for i, j in product(range(3), repeat=2):
        a = 6 + 2 * (3*i+j)
        join(i, a)
        join(a, a+1)
        join(a+1, j+3)
        middle_links.append((a, a+1))
        if i == 0:
            xp.append(a)
        if j == 0:
            yp.append(a+1)
    for center in (0, 3):
        for v in list(adj[center]):
            adj[v].remove(center)
        adj[center].clear()
    mates = [tuple(v for i,v in enumerate(ports) if i != exposed)
             for ports,exposed in ((xp,x_exposed), (yp,y_exposed))]
    for u,v in mates:
        join(u,v)
    edges, cycles = circuits(adj)
    mate_mask = sum(1 << edges.index(edge) for edge in mates)
    res = []
    for cycle in cycles:
        count = (cycle & mate_mask).bit_count()
        if count == 1:
            continue
        strands = tuple(i for i,e in enumerate(middle_links) if cycle >> edges.index(e) & 1)
        res.append((count, cycle.bit_count(), strands))
    return res


def residue_test():
    for a,b in ((0,0),(0,1),(1,0),(1,1)):
        cycles = forms(a,b)
        print('exposed positions', a,b,'(0 = along central strand)', cycles)
        for modulus in (4,8):
            # A residue level is realizable by replacing each middle reference edge
            # by an odd path of length 1+2r, with all new vertices private.
            counts = Counter()
            for rs in product(range(modulus//2), repeat=9):
                hits = frozenset(m for m,n,s in cycles if (n+2*sum(rs[i] for i in s))%modulus == 0)
                counts[tuple(sorted(hits))] += 1
            print('modulus',modulus,'types of mate counts attaining residue zero',dict(counts))


if __name__ == '__main__':
    if '--heawood' in sys.argv:
        heawood()
    else:
        residue_test()
