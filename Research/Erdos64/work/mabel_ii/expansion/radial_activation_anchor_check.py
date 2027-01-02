"""Controls of the two-anchor proof. The inputs about metric growth are external."""
from itertools import combinations, product
from random import Random

import networkx as nx


def edges(path):
    return {frozenset(e) for e in zip(path, path[1:])}


def anchor_atlas():
    graphs = anchors = eligible = lone_cuts = 0
    for graph in nx.graph_atlas_g():
        if len(graph) < 6 or min(dict(graph.degree()).values()) < 3:
            continue
        if nx.node_connectivity(graph) < 3:
            continue
        graphs += 1
        all_edges = frozenset(map(frozenset, graph.edges()))
        masks = {}
        for path in nx.simple_cycles(graph):
            cycle = edges(path + path[:1])
            for e, f in combinations(cycle, 2):
                if e.isdisjoint(f):
                    masks.setdefault(frozenset((e, f)), set()).update(cycle)
        for e, f in combinations(all_edges, 2):
            if not e.isdisjoint(f):
                continue
            anchors += 1
            covered = masks[frozenset((e, f))]
            fresh = {a for a in all_edges if a.isdisjoint(e | f)}
            missing = fresh - covered
            assert len(missing) <= 1
            if missing:
                check = graph.copy()
                check.remove_edges_from([tuple(e), tuple(f), tuple(next(iter(missing)))])
                assert not nx.is_connected(check)
                lone_cuts += 1
            for a, c in combinations(fresh, 2):
                if a & c:
                    eligible += 1
                    assert a in covered or c in covered
    assert eligible and lone_cuts
    print("3-connected atlas graphs, anchors, eligible 2-edge paths, lone cuts",
          graphs, anchors, eligible, lone_cuts)


def put(rep, path):
    a, b = path[0], path[-1]
    rep[a, b] = list(path)
    rep[b, a] = list(reversed(path))


def expand(rep, path):
    out = [path[0]]
    for a, b in zip(path, path[1:]):
        out.extend(rep[a, b][1:])
    return out


def reduce_support(whole, q):
    retained = whole.copy()
    protected = set(range(7))
    rep = {}
    for a, b in whole.edges():
        put(rep, [a, b])
    parallel = suppressions = 0
    while True:
        cut = None
        for a, b in combinations(retained, 2):
            lost = set(retained) - {a, b}
            # The side containing all other protected sites must be kept.
            at = min(protected - {a, b})
            keep = {at}
            queue = [at]
            for v in queue:
                for w in retained[v]:
                    if w in lost and w not in keep:
                        keep.add(w)
                        queue.append(w)
            if keep != lost:
                cut = a, b
                drop = lost - keep
                assert not (drop & protected)
                break
        if cut is None:
            break
        suppressions += 1
        section = [v for v in q if v in retained]
        hits = [i for i, v in enumerate(section) if v in drop]
        use = None
        if hits:
            i, j = hits[0], hits[-1]
            assert hits == list(range(i, j + 1))
            use = section[i - 1:j + 2]
            assert set((use[0], use[-1])) == {a, b}
            parallel += int(retained.has_edge(a, b))
        elif not retained.has_edge(a, b):
            use = nx.shortest_path(retained.subgraph(drop | {a, b}), a, b)
        if use is not None:
            put(rep, expand(rep, use))
        retained.remove_nodes_from(drop)
        retained.add_edge(a, b)
        assert expand(rep, [v for v in q if v in retained]) == q
    assert nx.node_connectivity(retained) >= 3
    assert rep[0, 1] == [0, 1] and rep[2, 3] == [2, 3]
    return retained, rep, suppressions, parallel

def check_suppression():
    rng = Random(8673651)
    rounds = suppressions = parallels = windows = 0
    for _ in range(120):
        h = nx.complete_graph(7)
        removable = [e for e in h.edges() if e not in [(0, 1), (2, 3)]]
        for i, (a, b) in enumerate(rng.sample(removable, rng.randint(1, 5)), start=7):
            h.remove_edge(a, b)
            h.add_edges_from([(a, i), (i, b)])
        # Subdividing K7 protects the original seven sites. Retained degree-two
        # sites hit by q can become new vertices of the torso.
        middle = list(range(7, len(h)))
        rng.shuffle(middle)
        middle.insert(rng.randint(0, len(middle)), 5)
        q = [4]
        current = len(h)
        for v in middle + [6]:
            m = rng.randint(2, 5)
            q.extend(range(current, current + m))
            current += m
            q.append(v)
        whole = h.copy()
        nx.add_path(whole, q)
        torso, rep, count, parallel = reduce_support(whole, q)
        assert set(torso) <= set(h)
        suppressions += count
        parallels += parallel
        tops = []
        for half in [q[:q.index(5) + 1], q[q.index(5):]]:
            path = [v for v in half if v in torso]
            assert expand(rep, path) == half
            tops.append(max(zip(path, path[1:]), key=lambda ab: len(rep[ab])))
        assert frozenset(tops[0]) != frozenset(tops[1])
        for route in nx.all_simple_paths(torso, 0, 1):
            used = edges(route)
            if frozenset((2, 3)) not in used:
                continue
            selected = [ab for ab in tops if frozenset(ab) in used]
            if not selected:
                continue
            lift = expand(rep, route)
            assert len(set(lift)) == len(lift)
            assert nx.is_simple_path(whole, lift)
            assert any((a, b) in [(2, 3), (3, 2)] for a, b in zip(lift, lift[1:]))
            for ab in selected:
                walk = rep[ab]
                if lift.index(ab[0]) > lift.index(ab[1]):
                    walk = walk[::-1]
                i = lift.index(walk[0])
                assert lift[i:i + len(walk)] == walk
                windows += sum(u not in h and v not in h for u, v in zip(walk, walk[1:]))
            break
        else:
            raise AssertionError("no two-anchor route through either chosen edge")
        rounds += 1
    assert parallels and windows
    print("graphs, pair suppressions, preferred parallels, traversed off-support steps",
          rounds, suppressions, parallels, windows)


def test_steps():
    count = 0
    for g in range(1, 10):
        for increments in product(range(1, g + 1), repeat=4):
            prices = set(range(g + 1))
            for inc in increments:
                prices |= {p + inc for p in prices}
            assert prices == set(range(g + 1 + sum(increments)))
            count += 1
    print("fixed-width reserve and mixed step lists", count)


if __name__ == "__main__":
    anchor_atlas()
    check_suppression()
    test_steps()
