"""Check the cut reconnection criterion against a literal split-path graph."""

from itertools import permutations, product


def transitions(ordered_edges):
    groups = [{}, {}]
    for i, edge in enumerate(ordered_edges):
        for side, vertex in enumerate(edge):
            groups[side].setdefault(vertex, []).append(i)
    result = []
    for group in groups:
        pairing = list(range(len(ordered_edges)))
        for slots in group.values():
            assert len(slots) == 2
            i, j = slots
            pairing[i], pairing[j] = j, i
        result.append(pairing)
    return result


def formula(ordered_edges):
    left, right = transitions(ordered_edges)
    q = len(left)
    reached, i = set(), 0
    while i not in reached:
        reached.add(i)
        i = left[i]
        reached.add(i)
        i = (right[(i - 1) % q] + 1) % q
    return len(reached) == q


def joined_path(ordered_edges):
    q = len(ordered_edges)
    # Each retained path segment can be contracted to a single edge.
    graph = [set() for _ in range(2 * q)]
    def join(a, b):
        graph[a].add(b)
        graph[b].add(a)
    for i in range(q - 1):
        join(2 * i + 1, 2 * i + 2)
    for side in range(2):
        hubs = {}
        for i, edge in enumerate(ordered_edges):
            hubs.setdefault(edge[side], []).append(2 * i + side)
        for pair in hubs.values():
            assert len(pair) == 2
            join(*pair)
    visit, stack = {0}, [0]
    while stack:
        for v in graph[stack.pop()] - visit:
            visit.add(v)
            stack.append(v)
    return len(visit) == len(graph)


def cycles(edges):
    graph = {}
    for idx, (a, b) in enumerate(edges):
        u, v = (0, a), (1, b)
        graph.setdefault(u, []).append((v, idx))
        graph.setdefault(v, []).append((u, idx))
    found = set()
    for root in graph:
        stack = [(root, {root}, ())]
        while stack:
            u, sites, path = stack.pop()
            for v, e in graph[u]:
                if v == root and len(path) >= 3:
                    found.add(tuple(sorted(path + (e,))))
                elif v > root and v not in sites:
                    stack.append((v, sites | {v}, path + (e,)))
    return sorted(found)


def reverse_hub_check(m=4, spacer=7):
    count = 2 * m
    length = count + (count - 1) * spacer
    graph = [set() for _ in range(length + 1 + m + 2)]
    def edge(a, b):
        graph[a].add(b)
        graph[b].add(a)
    for i in range(length):
        edge(i, i + 1)
    upper = length + 1
    lower = upper + 1
    for j in range(count):
        left = (spacer + 1) * j
        col = j if j < m else 2 * m - 1 - j
        edge(left, upper if j < m else lower)
        edge(left + 1, lower + 1 + col)

    longest = 0
    stack = [(0, {0})]
    while stack:
        u, sites = stack.pop()
        if u == length:
            longest = max(longest, len(sites) - 1)
            continue
        for v in graph[u] - sites:
            stack.append((v, sites | {v}))
    assert longest == length

    # Time-order positions of R's in the two opposite rows at columns 0,1.
    p = spacer + 1
    top0, top1 = 1, p + 1
    bot0, bot1 = (count - 1) * p + 1, (count - 2) * p + 1
    trace = [upper, top0 - 1, top0, lower + 1, bot0]
    trace += list(range(bot0 - 1, bot1 - 1, -1))
    trace += [lower + 2, top1, top1 - 1]
    assert all(b in graph[a] for a, b in zip(trace, trace[1:] + trace[:1]))
    assert len(set(trace)) == len(trace) == 16
    print(f"reverse K2,{m} physical calibration: longest={longest}; "
          f"verified dyadic witness={len(trace)}")


def check():
    base = list(product(range(3), repeat=2))
    rectangles = [c for c in cycles(base) if len(c) == 4]
    assert len(rectangles) == 9
    rect = [base[e] for e in rectangles[0]]
    good = sum(map(formula, permutations(rect)))
    assert good == 16
    for order in permutations(rect):
        assert formula(order) == joined_path(order)

    # Fix the first edge using cyclic symmetry and symmetry of K3,3. Cache
    # four-slot tests by the induced relative edge order.
    allowed = {tuple(rect.index(x) for x in order)
               for order in permutations(rect) if not formula(order)}
    # Every rectangle's lexicographically ordered four edges have the same
    # row/column incidences, hence the same eight avoiding permutations.
    for rest in permutations(range(1, 9)):
        order = (0,) + rest
        pos = {edge: i for i, edge in enumerate(order)}
        assert any(tuple(sorted(range(4), key=lambda j: pos[c[j]])) not in allowed
                   for c in rectangles)

    subdivided = []
    for e, (u, v) in enumerate(base):
        a, b = 3 + 2 * e, 4 + 2 * e
        # Internal row and column labels live on their respective sides.
        subdivided.extend([(u, a), (a, a), (a, b), (b, b), (b, v)])
    subcycles = cycles(subdivided)
    assert len(subcycles) == 15
    for c in subcycles:
        ordered = [subdivided[i] for i in c]
        assert not formula(ordered) and not joined_path(ordered)
    print(f"good rectangle orders={good}/24; full K3,3 orders covered=362880")
    print(f"five-edge subdivision: {len(subdivided)} cuts, "
          f"{len(subcycles)} simple cycles, none gives one joined path")
    reverse_hub_check()


if __name__ == "__main__":
    check()
