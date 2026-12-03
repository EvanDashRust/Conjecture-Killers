"""Independent GF(2) ring-boundary replay of the residual three-hexagon square."""
from collections import Counter
from itertools import combinations, product


def ring_options():
    by_syndrome = {}
    for subset in range(64):
        syndrome = 0
        arcs = []
        for i in range(6):
            j = (i+1) % 6
            if subset >> i & 1:
                syndrome ^= (1 << i) | (1 << j)
                arcs.append((i,j))
        by_syndrome.setdefault(syndrome, []).append(arcs)
    assert all(len(v) == 2 for v in by_syndrome.values())
    return by_syndrome


OPTIONS = ring_options()


def layouts():
    for short in range(3):
        end = [3]*3
        end[short] = 2
        offsets = [1]
        for i in range(2):
            offsets.append((1 + offsets[-1] + end[i]) % 2)
        assert (offsets[2] + end[2]) % 2 == 1
        branches = []
        for turn in end:
            allowed = []
            for triple in combinations(range(6),3):
                if 0 not in triple or turn not in triple:
                    continue
                a,b,c = triple
                if max(b-a,c-b,6+a-c) <= 3:
                    allowed.append(set(triple))
            branches.append(allowed)
        for B in product(*branches):
            marks = [set(range(6)) - b for b in B]
            bonds = []
            for i,j in [(0,1),(1,2),(0,2)]:
                bonds.append([(6*i+a,6*j+b) for a,b in product(marks[i],marks[j])
                              if (a+offsets[i]-b-offsets[j]) % 2 == 0])
            links = [(18,0),(end[0],6),(6+end[1],12),(12+end[2],18)]
            for chosen in product(*bonds):
                if len({v for e in chosen for v in e}) == 6:
                    yield short,links+list(chosen)


def circuits(joins):
    # Select inter-block edges, then solve the parity boundary separately in
    # each C6. A total length of sixteen is accepted only for ONE component.
    for pattern in range(1,128):
        mates = (pattern >> 4).bit_count()
        if mates not in (0,2):
            continue
        exterior = [e for i,e in enumerate(joins) if pattern >> i & 1]
        syndrome = 0
        for a,b in exterior:
            syndrome ^= (1<<a) | (1<<b)
        if syndrome >> 18:
            continue
        options = [OPTIONS.get((syndrome>>(6*i)) & 63, ()) for i in range(3)]
        for rings in product(*options):
            if len(exterior) + sum(map(len,rings)) != 16:
                continue
            adj = {}
            local = [(6*i+a,6*i+b) for i,es in enumerate(rings) for a,b in es]
            for a,b in exterior + local:
                adj.setdefault(a,[]).append(b)
                adj.setdefault(b,[]).append(a)
            assert all(len(ns) == 2 for ns in adj.values())
            start = next(iter(adj))
            previous = start
            current = adj[start][0]
            length = 1
            while current != start:
                a,b = adj[current]
                previous,current = current, b if a == previous else a
                length += 1
            if length == 16:
                yield mates


if __name__ == "__main__":
    hist = Counter()
    for short, joins in layouts():
        possible = frozenset(circuits(joins))
        hist[short,tuple(sorted(possible))] += 1
        assert possible
    assert sum(hist.values()) == 3936
    print("Short turn position, available C16 mate counts, layouts")
    for key,count in sorted(hist.items()):
        print(key,count)
    print("Total", sum(hist.values()))
