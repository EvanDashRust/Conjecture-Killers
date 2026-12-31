"""Local finite controls for absolute_chord_quota and priority_quotient.

These checks do not test local convergence, stationary recurrence, existence
of balanced subdivisions, or the asymptotic implication.
"""

from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

seed = Random(731601)
counts = Counter()


def edges_of(cycle):
    return list(zip(cycle, cycle[1:] + cycle[:1]))


def edge(x, y):
    return min(x, y), max(x, y)


def pairs(sites):
    if not sites:
        yield []
    else:
        for j in range(1, len(sites)):
            for rest in pairs(sites[1:j] + sites[j + 1 :]):
                yield [(sites[0], sites[j])] + rest


def finite_leaf():
    # When the unmarked high path has order h, its W partners must be
    # partitioned into equal-neighbor or adjacent-neighbor pairs.
    for h in range(2, 9):
        for matching in pairs(list(range(h))):
            for status in product((0, 1), repeat=len(matching)):
                g = nx.cycle_graph(h + 1)
                w = set()
                for (i, j), same in zip(matching, status):
                    a = len(g)
                    b = a if same else a + 1
                    w.update([a, b])
                    g.add_edges_from([(i, a), (j, b)])
                    if a != b:
                        g.add_edge(a, b)
                counts["leaf configurations"] += 1
                if any(len(w & set(g[v])) >= 2 for v in g):
                    continue
                if any(
                    len(p) == 7
                    for x, y in combinations(w, 2)
                    for p in nx.all_simple_paths(g, x, y, cutoff=6)
                ):
                    continue
                counts["leaf cases after distance tests"] += 1
                assert any(
                    len(c) in (4, 8) or g.subgraph(c).number_of_edges() > len(c)
                    for c in nx.simple_cycles(g)
                )


def priority(g):
    # Check every mask at trivalent-or-higher candidate vertices.
    candidates = [v for v in g if g.degree(v) >= 3]
    if not candidates:
        return
    pairs_at = {v: tuple(sorted(g[v])[:2]) for v in candidates}
    for mask in range(1 << len(candidates)):
        chosen = {x for i, x in enumerate(candidates) if (mask >> i) & 1}
        J = nx.Graph()
        J.add_nodes_from(g)
        colors = {x: 1 for x in chosen}
        senders = set()
        K = len(g) + 2
        for x in chosen:
            if not set(pairs_at[x]) & chosen:
                senders.add(x)
                J.add_edges_from([(x, y) for y in pairs_at[x]])
        residual = g.subgraph(set(g) - chosen)
        for comp in nx.connected_components(residual):
            root = min(comp)
            colors[root] = K
            for x, y in nx.bfs_edges(residual, root):
                J.add_edge(x, y)
                colors[y] = colors[x] - 1
        assert J.number_of_edges() == (
            len(g) - len(chosen) - nx.number_connected_components(residual)
            + 2 * len(senders)
        )
        counts["retention masks"] += 1
        for c in nx.simple_cycles(J):
            good = 0
            for i, x in enumerate(c):
                y, z = c[i - 1], c[(i + 1) % len(c)]
                if colors[x] < min(colors[y], colors[z]):
                    assert x in senders and set(pairs_at[x]) == {y, z}
                    good += 1
            assert 2 * K * good >= len(c)
            counts["retained cycles"] += 1


def split(g, cycles, L):
    short = [c for c in cycles if len(c) <= L]
    tags = nx.utils.UnionFind()
    included = set()
    for c in short:
        for j, x in enumerate(c):
            y, z = c[j - 1], c[(j + 1) % len(c)]
            tags.union((x, y), (x, z))
            included.add(edge(x, y))
    X = nx.Graph()
    for x, y in included:
        X.add_edge(tags[x, y], tags[y, x])
    free = [edge(x, y) for x, y in g.edges if edge(x, y) not in included]
    roles = Counter(x for x, _ in X)
    for x, y in free:
        roles[x] += 1
        roles[y] += 1
    return short, X, tags, free, roles


def forest_projection(g, cycles, L, seeds):
    _, X, tags, free, roles = split(g, cycles, L)
    # A representative is retained only at the precise copy belonging to S.
    collapse = {p: p for p in X}
    physical = {x: x for x in g}
    turns = set()
    marked = {}
    for c in seeds:
        p = tags[c[0], c[1]]
        turns.add(p)
        marked[c[0]] = {x for x in c if roles[x] >= 2}
        for x, y in edges_of(c):
            collapse[tags[x, y]] = p
            physical[x] = c[0]
    terminals = {collapse[p] for p in X if roles[p[0]] >= 2} | turns
    selected = list(free)
    missed = Counter()
    for block in nx.connected_components(X):
        H = nx.Graph()
        H.add_nodes_from(collapse[p] for p in block)
        if len(set(p[0] for p in block)) < len(block):
            counts["trees containing repeated physical copies"] += 1
        for p, q in X.subgraph(block).edges:
            a, b = collapse[p], collapse[q]
            if a != b:
                H.add_edge(a, b, weight=seed.random(), seam=(p[0], q[0]))
        T = nx.minimum_spanning_tree(H)
        D = set(T) & terminals
        if len(D) < 2:
            for p in D - turns:
                missed[p[0]] += 1
            continue
        while True:
            peel = [p for p in T if p not in D and T.degree(p) < 2]
            if not peel:
                break
            T.remove_nodes_from(peel)
        selected.extend(data["seam"] for _, _, data in T.edges(data=True))
    Q = nx.MultiGraph()
    actual = Counter()
    for x, y in selected:
        Q.add_edge(physical[x], physical[y])
        actual[x] += 1
        actual[y] += 1
    B = max((len(c) for c in seeds), default=1)
    for x in g:
        if roles[x] >= 2:
            assert actual[x] >= roles[x] - missed[x] - int(
                any(x in c for c in seeds)
            )
    for x, sockets in marked.items():
        for y in sockets:
            assert actual[y] >= 1 or missed[y] >= 1
    for c in nx.simple_cycles(Q):
        assert B * len(c) > L
        counts["quotient cycles"] += 1
    counts["projections"] += 1
    counts["projections with seeds"] += bool(seeds)


def run_graph(g):
    cycles = list(nx.simple_cycles(g, length_bound=8))
    if len(g) <= 6:
        priority(g)
    for L in (3, 5, 7):
        short = [c for c in cycles if len(c) <= L]
        forest_projection(g, cycles, L, [])
        if short:
            seed.shuffle(short)
            support = set()
            seeds = []
            for c in short:
                if len(c) <= 4 and support.isdisjoint(c):
                    support.update(c)
                    seeds.append(c)
            if seeds:
                forest_projection(g, cycles, L, seeds)


def entropy_check():
    # Finite windows with one exit shared by each partnering pair.
    # Stationarity is not presumed or tested on these finite truncations.
    g = nx.balanced_tree(2, 6)
    d = dict(nx.all_pairs_shortest_path_length(g))
    for _ in range(120):
        chosen = []
        candidates = list(g)
        seed.shuffle(candidates)
        for x in candidates:
            trial = chosen + [x]
            if all(sum(d[u][v] in (4, 12) for v in trial) <= 1 for u in trial):
                chosen.append(x)
        for x in chosen:
            for v in g:
                if d[v][x] != 6:
                    continue
                path = nx.shortest_path(g, x, v)
                choices = 0
                for h in (2, 6):
                    start = path[h]
                    options = {nx.shortest_path(g, start, y)[1]
                               for y in chosen if d[start][y] == h}
                    choices += len(options) > 1
                assert choices <= 1
                counts["entropy successful trajectories"] += 1


def arithmetic():
    for K in (2, 5, 100, 80003, 10**9):
        for R in (1, 8, 230, 10**12):
            for d in (1, 2, 17, 10**7):
                s = 10 * R
                t = 100 * K * R**2
                assert (s + 1) * d - R * d - 2 * R >= 7 * R * d
                assert (2 * t - 1) * 7 * R * d > (4 * t + 2) * R * d
                assert (4 * t + 2) * d > 2 * K * (2 * R + 1 + 2 * (s + 3) * R * d)
                counts["slot inequalities"] += 1
    # alpha = reciprocal of the first parameter, beta inverse integral.
    for a, B, delta in product((1, 2, 31, 10**4), (1, 2, 11, 10**6), (3, 91, 10**5)):
        r = (200 * a) ** 2
        K = 2 * r + 3
        R = 2 + delta * 4000 * a**2
        beta_inv = 2 * delta * R * 1000 * a**2
        k = 10**4 * B * K
        N = 10**6 * B * k
        M = 10**4 * N + delta
        G = 10**9 * B * (M + K + R + r) * beta_inv
        t = G // 2
        assert t >= 128 * B * R
        assert t // 4 + 2 * R < t
        assert k * t > 4 * K * (4 * B * t + 1)
        assert 400 * (4 * N + 30) + delta < M
        assert 1040 * B * M * beta_inv < G
        assert 10 * N + 160 * B * (k + 10) < 72 * (N - k - 3)
        # At u=N the long-reserve baseline is below the stated bound,
        # and t is long enough for the asserted count of interior minima.
        assert 4 * N + 256 * B * (k + 2) + (N + 3) + 768 * B + (2 * N + 6) <= 16 * N + 256 * B * (k + 10)
        assert (98 * t) // (200 * K) - 2 >= t // (4 * K) + 1
        counts["bounded degree inequalities"] += 1


if __name__ == "__main__":
    finite_leaf()
    arithmetic()
    entropy_check()
    for g in nx.graph_atlas_g():
        if len(g) >= 3 and nx.is_connected(g):
            run_graph(g)
    for length in (17, 22, 24):
        g = nx.Graph()
        for i in range(length):
            g.add_edge(i, (i + 1) % length)
            if i + 2 <= length:
                g.add_edge(i, (i + 2) % length)
            if i % 3 == 0:
                g.add_edge(i, length + i)
        run_graph(g)
    assert counts["trees containing repeated physical copies"] > 0
    print("Local checks passed. No proof verification or order bound.")
    print("NetworkX", nx.__version__)
    for k, v in sorted(counts.items()):
        print(k, v)
