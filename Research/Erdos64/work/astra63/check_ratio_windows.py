"""Finite controls for ratio_window_structure.md, using only Python.

No graph here is claimed to be a minimal witness. Terminal charts test
path geometry, including possible contacts at the original poles.
"""
from itertools import combinations, permutations, product
from functools import lru_cache


def vertices_reached(n, edges, gone):
    alive = set(range(n)).difference(gone)
    if not alive:
        return True
    reached = {min(alive)}
    old_size = 0
    while len(reached) != old_size:
        old_size = len(reached)
        for x, y in edges:
            if x in reached and y in alive:
                reached.add(y)
            if y in reached and x in alive:
                reached.add(x)
    return reached == alive


def graphs(n, k):
    pairs = list(combinations(range(n), 2))
    cuts = list(combinations(range(n), k - 1))
    for mask in range(1 << len(pairs)):
        if 2 * mask.bit_count() < k*n:
            continue
        edges = frozenset(e for i, e in enumerate(pairs) if mask >> i & 1)
        if any(sum(v in e for e in edges) < k for v in range(n)):
            continue
        if all(vertices_reached(n, edges, cut) for cut in cuts):
            yield edges


@lru_cache(maxsize=50000)
def paths(n, edges, start, end):
    found = []

    def visit(prefix):
        if prefix[-1] == end:
            found.append(prefix)
            return
        for u, v in edges:
            if prefix[-1] == v:
                u, v = v, u
            if prefix[-1] == u and v not in prefix:
                visit(prefix + (v,))
    visit((start,))
    return tuple(found)


def two_links(n, edges, first_targets, second_targets):
    # Ordered sides are free.
    best = None
    for s, t in ((0, 1), (1, 0)):
        for x, y in product(first_targets, second_targets):
            if x == y:
                continue
            for p in paths(n, edges, s, x):
                if t in p or y in p:
                    continue
                for q in paths(n, edges, t, y):
                    if not set(p).isdisjoint(q):
                        continue
                    p_cut = p[:1+next(i for i, u in enumerate(p)
                                     if u in first_targets)]
                    q_cut = q[:1+next(i for i, u in enumerate(q)
                                     if u in second_targets)]
                    test = (len(p_cut)+len(q_cut), p_cut, q_cut)
                    best = test if best is None else min(best, test)
    return None if best is None else best[1:]


def activated_prefixes(i, e, j, entry):
    # Replace edge e by two internally disjoint 3-paths. Vertex d=j
    # is one of the two internal vertices of the first path.
    u, v = e
    a, d, b, c = ((i, k) for k in range(4))
    r = (u, a, d, v)
    s = (u, b, c, v)
    if entry == v:
        r, s, j = r[::-1], s[::-1], 3-j
    return r[:j+1], s + r[-2:j-1:-1]


def validate_variation(trace_a, trace_b):
    for r in (trace_a, trace_b):
        assert len(r) == len(set(r)), r
        assert {r[0], r[-1]} == {0, 1}
    assert len(trace_b) - len(trace_a) in (2, 4)


def restore_other(path, other):
    sequence = [path[0]]
    for u, v in zip(path, path[1:]):
        if {u, v} == set(other):
            sequence.extend((("other", 0), ("other", 1)))
        sequence.append(v)
    return tuple(sequence)


def single_link(n, edges, y, e):
    def contains(p, vs):
        return any(x in vs for x in p)
    for s, t in ((0, 1), (1, 0)):
        for u in e:
            for p in paths(n, edges - {e}, s, u):
                if y in p or contains(p[:-1], e):
                    continue
                for q in paths(n, edges - {e}, t, y):
                    if set(p).isdisjoint(q) and not contains(q, e):
                        return p, q
    return None


def restored_targets():
    uses = [0, 0, 0]
    opposite_blocked = 0
    marker = (0, 1)
    for n in range(3, 6):
        for graph in graphs(n, 2):
            if marker not in graph:
                continue
            for edges in (graph, graph - {marker}):
                for e0, f0 in combinations(edges, 2):
                    for y in range(n+1):  # n is a fresh exterior vertex
                        if y in e0 or y in f0:
                            continue
                        e, f = e0, f0
                        allowed = frozenset(edge for edge in edges-{e, f}
                                            if y not in edge)
                        links = None if y in marker else two_links(n, allowed, e, f)
                        if links:
                            p, q = links
                            if set(e) & set(q):
                                opposite_blocked += 1
                                p, q, e, f = q, p, f, e
                            assert not set(e) & set(q)
                            for i, j in product((1, 2), repeat=2):
                                a, b = activated_prefixes(0, e, i, p[-1])
                                u, _ = activated_prefixes(1, f, j, q[-1])
                                tail = (y,) + u[::-1] + q[-2::-1]
                                validate_variation(p[:-1]+a+tail,
                                                   p[:-1]+b+tail)
                                uses[int(y < n)] += 1
                        else:
                            assert y < n
                            links = single_link(n, edges, y, e)
                            if not links:
                                e, f = f, e
                                links = single_link(n, edges, y, e)
                            p, q = links
                            p = restore_other(p, f)
                            q = restore_other(q, f)
                            for i in (1, 2):
                                a, b = activated_prefixes(0, e, i, p[-1])
                                validate_variation(p[:-1]+a+q[::-1],
                                                   p[:-1]+b+q[::-1])
                                uses[2] += 1
    print("two-factor traces, exterior, interior and single access", *uses)
    print("charts reversing roles to release a pole", opposite_blocked)


def stationary_rigid():
    count = walks = 0
    for n in range(4, 7):
        for graph in graphs(n, 3):
            y = 0
            neighbors = [k for k in range(1, n) if (0, k) in graph]
            for u, v in permutations(neighbors, 2):
                other = graph - {(y, v)}
                rem = frozenset(e for e in graph if y not in e)
                assert all(vertices_reached(n, rem, (y, k))
                           for k in range(1, n))
                actual = set(p for p in paths(n, other, y, v)
                             if p[1] == u)
                inserted = set((y,)+p for p in paths(n, rem, u, v))
                assert inserted == actual and inserted
                count += 1
                walks += len(inserted)
    print("stationary rigid charts and exact path correspondences", count, walks)


def clean_strip(rung, a, b):
    # Vertices 0,1,2 on the top rail, 3,4,5 on the bottom.
    adj = [set() for _ in range(6)]

    def add_path(u, v, length):
        for _ in range(length-1):
            w = len(adj)
            adj.append({u})
            adj[u].add(w)
            u = w
        adj[u].add(v)
        adj[v].add(u)
    for i in range(3):
        add_path(i, i+3, rung)
    for u in (0, 3):
        add_path(u, u+1, a)
        add_path(u+1, u+2, b)
    return adj


def allowed_assignments(adj):
    # Each integer mask designates the D contacts, others being W.
    inner = set(range(6, len(adj)))
    if any(len(neighbors & inner) >= 3 for neighbors in adj):
        return 0
    crossings = []
    adjacent = []
    thetas = []
    for start in range(len(adj)):
        pending = [(start,)]
        while pending:
            path = pending.pop()
            a, u = path[0], path[-1]
            if len(path) in (4, 8, 16) and a in adj[u]:
                return 0
            if a in inner and u in inner and a < u:
                if len(path) in (3, 7):
                    crossings.append((a, u))
                if len(path) == 2:
                    adjacent.append((a, u))
            if len(path) == 3 and a in inner and u in inner:
                for b in (adj[a] & inner).difference(path):
                    thetas.append((a, b, u))
            if len(path) < 16:
                pending.extend(path+(v,) for v in adj[u] if v not in path)
    possible = 0
    for mask in range(1 << len(inner)):
        direct = {v for v in inner if mask >> (v-6) & 1}
        if any(x in direct and y in direct for x, y in crossings):
            continue
        if any(x not in direct and y not in direct for x, y in adjacent):
            continue
        if any(x in direct and y not in direct and z not in direct
               for x, y, z in thetas):
            continue
        possible += 1
    return possible


def three_bands():
    assignment_space = 0
    for rung, a, b in product((2, 3), (1, 2, 3), (1, 2, 3)):
        adj = clean_strip(rung, a, b)
        assignment_space += 2**(len(adj)-6)
        assert not allowed_assignments(adj), (rung, a, b)
    print("clean three-band charts, D/W assignments ruled out",
          18, assignment_space)


def placement_pairs():
    total = 0
    for g in (16, 32, 64, 128, 256):
        powers = [1 << i for i in range(g.bit_length()-2)]
        for b in range(g, 2*g):
            for j in range(1, g//2):
                for x, y in product(powers, repeat=2):
                    sites = {x, g-x, (j+y) % b, (j-y+g) % b}
                    assert len(sites) >= 3, (g, b, j, x, y)
                    total += 1
    print("short conflicting pairs in cyclic placement", total)


if __name__ == "__main__":
    assert __debug__
    restored_targets()
    stationary_rigid()
    three_bands()
    placement_pairs()
