"""Cycle-basis controls for radial_five.md. No comparison assumptions."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

T = Counter()


def cycle_edges(order):
    return frozenset(frozenset((v, w)) for v, w in zip(order, order[1:] + order[:1]))


def rank_select(g, rng):
    number = {frozenset(edge): i for i, edge in enumerate(g.edges)}
    rows = [[], []]
    for cycle in nx.simple_cycles(g, length_bound=8):
        assert len(cycle) not in (4, 8)
        if len(cycle) in (3, 5):
            rows[len(cycle) == 5].append(cycle_edges(cycle))
    rng.shuffle(rows[1])
    pivots = {}
    selected = [[], []]
    for stage in range(2):
        for candidate in rows[stage]:
            x = sum(1 << number[e] for e in candidate)
            while x:
                v = x.bit_length() - 1
                if v not in pivots:
                    pivots[v] = x
                    selected[stage].append(candidate)
                    break
                x ^= pivots[v]
    assert len(rows[0]) == len(selected[0])
    T["dependent_pentagons"] += len(rows[1]) - len(selected[1])
    return selected


def check(g, rng):
    assert all(min(g.degree(u), g.degree(v)) <= 3 for u, v in g.edges)
    triangles, pentagons = rank_select(g, rng)
    rank = g.number_of_edges() - len(g) + nx.number_connected_components(g)
    tau = rank - len(triangles) - len(pentagons)
    z = sum(max(0, 3 - d) for _, d in g.degree())
    assert len(g) <= 54 * (tau - nx.number_connected_components(g)) + 25 * z

    common = {}
    joins = nx.Graph()
    joins.add_nodes_from(range(len(pentagons)))
    for i, j in combinations(joins, 2):
        a = pentagons[i] & pentagons[j]
        if a:
            assert len(a) == 2 and len(set().union(*a)) == 3
            common.setdefault(a, set()).update((i, j))
            joins.add_edge(i, j)
    assert all(not (a & b) for a, b in combinations(common, 2))
    auxiliary = nx.Graph()
    auxiliary.add_nodes_from(common)
    for a, b in combinations(common, 2):
        if common[a] & common[b]:
            auxiliary.add_edge(a, b)
    assert all(d <= 1 for _, d in auxiliary.degree())
    for ids in nx.connected_components(joins):
        edges = set().union(*(pentagons[i] for i in ids))
        assert len(edges) == 3 * len(ids) + 2
        T[f"shared_paths_{sum(bool(s & ids) for s in common.values())}"] += 1
    T["graphs"] += 1
    class_control(g, triangles, pentagons, tau, z)


def class_control(g, triangles, pentagons, tau, z):
    parent = {frozenset(e): frozenset(e) for e in g.edges}

    def rep(e):
        while parent[e] != e:
            e = parent[e]
        return e

    for c in triangles + pentagons:
        root = rep(next(iter(c)))
        for e in c:
            parent[rep(e)] = root
    components = {}
    for edge in parent:
        components.setdefault(rep(edge), set()).add(edge)
    contact = nx.number_connected_components(g) - len(g)
    for edges in components.values():
        sites = set().union(*edges)
        contact += len(sites) - 1
        if len(edges) == 1:
            continue
        C = nx.Graph([tuple(e) for e in edges])
        low = {v for v in C if C.degree(v) == 2}
        assert len(low) >= 3 and len(C) <= 9 * len(low)
        T["classes"] += 1
        ps = [p for p in pentagons if p <= edges]
        if not ps:
            assert len(edges) == 3
            continue
        buddies = nx.Graph()
        buddies.add_nodes_from(range(len(ps)))
        buddies.add_edges_from((i, j) for i, j in combinations(buddies, 2) if ps[i] & ps[j])
        pieces = [set().union(*(ps[i] for i in ids)) for ids in nx.connected_components(buddies)]
        keep = [set(H) for H in pieces]
        U = [set() for _ in pieces]
        S = [[] for _ in pieces]
        J = nx.MultiGraph()
        J.add_nodes_from(range(len(pieces)))
        for tri in triangles:
            if not tri <= edges:
                continue
            group = [i for i, H in enumerate(pieces) if tri & H]
            if len(group) == 1:
                keep[group[0]].update(tri)
                continue
            assert len(group) == 2
            i, j = group
            J.add_edge(i, j)
            T["seams"] += 1
            a, b = [next(iter(tri & pieces[k])) for k in group]
            assert len(a & b) == 1
            center = next(iter(a & b))
            for k in group:
                S[k].append(center)
                U[k].update(next(iter(tri & pieces[k])))
        assert nx.is_connected(J)
        f = 0
        for i in J:
            K = nx.Graph([tuple(e) for e in keep[i]])
            d = J.degree(i)
            demands = {v for v in K if K.degree(v) == 2 and v not in U[i]}
            assert len(demands) >= 3 - d and d <= 2
            local_low = set(K) & low
            if local_low:
                assert len(K) <= 6 * len(local_low) + 3 - d
            else:
                f += 1
                T["full_nodes"] += 1
                assert d == 1 and len(K) <= 7 and len(demands) == 2
                s = S[i][0]
                high = {v for v in K if C.degree(v) >= 4}
                assert high == demands | {s}
                for u, v in combinations(high, 2):
                    assert nx.shortest_path_length(K, u, v) == 2
                    assert any(len(path) == 5 for path in nx.all_simple_paths(K, u, v, cutoff=4))
            for s in S[i]:
                dist = nx.single_source_shortest_path_length(K, s)
                far = {v for v in K if C.degree(v) >= 4 and dist[v] > 2}
                assert not far or (d == len(far) == 1 and local_low)
        assert f <= 2
        if f:
            assert len(J) >= 4 + f
    assert contact <= tau
    assert len(g) <= 54 * (contact - nx.number_connected_components(g)) + 27 * z


def chain(count, close):
    # A genuine seam path with disjoint pentagons except for the high sites.
    # Merge two far sites to make the first node full without C4 or C8.
    g = nx.Graph()
    for j in range(count):
        x = 4 * j
        nx.add_cycle(g, (x, x + 1, x + 2, x + 4, x + 3))
        if j:
            g.add_edge(x - 1, x + 1)
    tip = 4 * count + 1
    nx.add_path(g, (1, tip, 2))
    if close:
        g = nx.relabel_nodes(g, {tip: 24, 0: 48})
    return g


def template(p, q):
    g = nx.Graph()
    if p == 0 and q == 0:
        nx.add_cycle(g, range(5))
    elif q == 0:
        nx.add_path(g, (0, 1, 2))
        for j in range(p):
            nx.add_path(g, (0, 3 + 2*j, 4 + 2*j, 2))
    else:
        nx.add_cycle(g, range(5))
        for j in range(p + q):
            nx.add_path(g, (0, 5 + 2*j, 6 + 2*j, 2 if j < p else 3))
    return g


def extension(g, e):
    u, v = e
    if min(g.degree(u), g.degree(v)) >= 3:
        return False
    for x in (u, v):
        if g.degree(x) >= 3 and any(g.degree(y) >= 4 for y in g[x]):
            return False
    # A simple old path of three or seven edges would close to C4 or C8.
    stack = [(u,)]
    while stack:
        path = stack.pop()
        if len(path) in (3, 7) and v in g[path[-1]]:
            return False
        if len(path) < 7:
            stack.extend(path + (z,) for z in g[path[-1]] if z != v and z not in path)
    return True


def triangle_tests(g, rng):
    # Try every single triangular chord and every single new tip,
    # then grow further legal triangles in shuffled order.
    choices = [(u, v) for u, v in nx.non_edges(g) if set(g[u]) & set(g[v])]
    choices += [(u, len(g), v) for u, v in g.edges]
    check(g, rng)
    for first in choices:
        h = g.copy()
        choices2 = [x for x in choices if x != first]
        rng.shuffle(choices2)
        for move in [first] + choices2:
            path = move if len(move) == 2 else (move[0], len(h), move[2])
            z = h.copy()
            nx.add_path(z, path[:-1])
            if not extension(z, path[-2:]):
                if move == first:
                    T["rejected_first"] += 1
                    break
                continue
            nx.add_path(z, path)
            if any(min(z.degree(u), z.degree(v)) >= 4 for u, v in z.edges):
                continue
            check(z, rng)
            h = z


def main():
    rng = Random(501548)
    for g in nx.graph_atlas_g():
        if not g or any(min(g.degree(u), g.degree(v)) >= 4 for u, v in g.edges):
            continue
        if any(len(c) == 4 for c in nx.simple_cycles(g)):
            continue
        check(g, rng)
    for p, q in [(0, 0)] + [(k, 0) for k in range(2, 8)] + [(1, k) for k in range(1, 7)]:
        triangle_tests(template(p, q), rng)
    for n in range(5, 32):
        for _ in range(10):
            g = nx.path_graph(n)
            pairs = list(nx.non_edges(g))
            rng.shuffle(pairs)
            for e in pairs:
                if extension(g, e):
                    g.add_edge(*e)
            check(g, rng)
    for length in range(13, 18):
        for close in (False, True):
            check(chain(length, close), rng)
    for k in sorted(T):
        print(k, T[k])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
