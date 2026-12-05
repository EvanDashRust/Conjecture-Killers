"""Complete small-distance supplement for ArbitraryMatchedGeodesicDetour.md."""
from itertools import permutations


def skeleton(d, partners):
    # 0 and 2*d-1 are common terminals. Each rung indexes one private path.
    end = 2*d-1
    graph = [[] for _ in range(2*d)]
    def edge(a, b, index):
        graph[a].append((b, index))
        graph[b].append((a, index))
    for rail in (range(1, d), range(d, end)):
        seq = [0, *rail, end]
        for a, b in zip(seq, seq[1:]):
            edge(a, b, 0)
    for i, j in enumerate(partners, 1):
        edge(i, j+d-1, i)
    return graph


def route_forms(graph, cycles):
    """A form is the number of rail edges and list of private rungs used."""
    end = len(graph)-1
    forms = set()
    def visit(start, v, used, rail_length, rungs):
        for w, i in graph[v]:
            base = rail_length+(i == 0)
            labels = rungs | (1 << i) if i else rungs
            if cycles and w == start and used.bit_count() >= 3:
                forms.add((base, labels))
            elif not used & (1 << w) and (not cycles or w > start):
                if not cycles and w == end:
                    forms.add((base, labels))
                else:
                    visit(start, w, used | (1 << w), base, labels)
    for v in (range(len(graph)) if cycles else (0,)):
        visit(v, v, 1 << v, 0, 0)
    return [(base, tuple(i for i in range(1, len(graph)//2)
                         if labels & (1 << i))) for base, labels in forms]


def check(d):
    tested = 0
    for perm in permutations(range(1, d)):
        graph = skeleton(d, perm)
        paths = route_forms(graph, False)
        cycles = route_forms(graph, True)
        delta = [0]+[abs(i-j) for i, j in enumerate(perm, 1)]
        lengths = [0]+[max(1, z) for z in delta[1:]]
        def value(form):
            base, labels = form
            return base+sum(lengths[i] for i in labels)
        def search(i):
            nonlocal tested
            if any(value(p) > 2*d for p in paths):
                return False
            if i == d:
                tested += 1
                if not any(n >= 4 and n & (n-1) == 0 for n in map(value, cycles)):
                    raise AssertionError((d, perm, lengths.copy()))
            else:
                old = lengths[i]
                for w in range(old, d-delta[i]+1):
                    lengths[i] = w
                    if not search(i+1):
                        break
                lengths[i] = old
            return True
        search(1)
    print(f"d={d} narrow weighted permutations={tested}, all contain a dyadic")


if __name__ == "__main__":
    for distance in range(2, 7):
        check(distance)
