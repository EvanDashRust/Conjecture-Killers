"""Independent finite controls for shared_three_orders.md. Run python -B."""
from itertools import combinations, product
from math import log2
from functools import lru_cache
from random import Random
import networkx as nx

rng = Random(20270102)


def out(g, a):
    return set().union(*(set(g[v]) for v in a)) - set(a)


def compress(g, a):
    b = out(g, a)
    assert len(b) == 3 and len(g) >= len(a) + 6
    node = min(a)
    h = g.copy()
    h.remove_nodes_from(a)
    remap = {}
    for u in b:
        ext = set(g[u]) - a
        assert ext
        if len(ext) == 1:
            new, = ext
            assert new not in b
            h.remove_node(u)
            remap[new] = u
        else:
            remap[u] = u
    assert len(remap) == 3
    h.add_edges_from((node, t) for t in remap)
    assert nx.node_connectivity(h) >= 3
    return h, node, remap


def atlas():
    n = 0
    for g in nx.graph_atlas_g():
        if len(g) != 7 or nx.node_connectivity(g) < 3:
            continue
        for v, d in g.degree:
            if d == 3:
                h, _, _ = compress(g, {v})
                assert nx.utils.graphs_equal(g, h)
                n += 1
    assert n > 0
    print(f"Order-seven atlas, eligible contractions {n}")


def layer(g, prev):
    cur = set(range(len(g), len(g) + 3))
    g.add_edges_from(combinations(cur, 2))
    g.add_edges_from(zip(sorted(prev), sorted(cur)))
    return cur


def build(bits, extra):
    g = nx.complete_graph(3)
    u = layer(g, {0, 1, 2})
    w = layer(g, u)
    if extra:
        for v in u:
            g.add_edge(1, v)
        g.add_edge(2, min(u))
    branches = []
    for j in range(2):
        c = layer(g, w)
        b = layer(g, c)
        a = frozenset(range(len(g), len(g) + 4))
        g.add_edges_from(combinations(a, 2))
        for i, v in enumerate(sorted(b)):
            if bits & (1 << (3 * j + i)):
                contact = len(g)
                g.add_edge(v, contact)
            else:
                contact = v
            g.add_edges_from((contact, q) for q in a if q != sorted(a)[i])
        branches.append(a)
    assert nx.node_connectivity(g) >= 3
    for x, y in g.edges:
        g[x][y]["cost"] = rng.randint(1, 20)
    return g, branches


@lru_cache(maxsize=512)
def proper_best(g, a, x, y):
    h = g.subgraph(a | {x, y})
    paths = (p for p in nx.all_simple_paths(h, x, y) if len(p) > 2)
    return max((nx.path_weight(g, p, "cost"), p) for p in paths)


def choose(g, x, marked):
    # Seek a compressed witness in the matching layers by shortest fragments.
    # Require each selected center in order up to reversal of the local pair.
    # A small complete matching of inner choices is tested, optimizing no cost.
    inside = set(g) - {0, 1, 2}
    centers = set(marked)
    for c, d in (tuple(centers), tuple(reversed(tuple(centers)))):
        for a, b in product(set(g[c]) - {marked[c]}, set(g[d]) - {marked[d]}):
            for tc, td in product((0, 1), repeat=2):
                ic, oc = (a, marked[c])[::1-2*tc]
                id_, od = (b, marked[d])[::1-2*td]
                reserve = {ic, oc, id_, od, c, d}
                leg = [x]
                ok = True
                for s, t, suffix in ((x, ic, [c, oc]), (oc, id_, [d, od])):
                    eligible = (inside - reserve - set(leg)) | {s, t}
                    try:
                        p = nx.shortest_path(g.subgraph(eligible), s, t)
                    except nx.NetworkXNoPath:
                        ok = False
                        break
                    leg.extend(p[1:] + suffix)
                if not ok:
                    continue
                for y in {0, 1, 2} - {x}:
                    eligible = (inside - set(leg)) | {od, y}
                    try:
                        p = nx.shortest_path(g.subgraph(eligible), od, y)
                    except nx.NetworkXNoPath:
                        continue
                    return leg + p[1:]
    raise AssertionError("no explicit two-center witness")


def nested():
    count = restored = cuts = 0
    for bits, extra in product(range(64), (False, True)):
        g, branches = build(bits, extra)
        h = g
        lifts = {}
        price = {}
        for a in branches:
            h, center, mp = compress(h, a)
            lifts[center] = a, mp
            price[center] = sorted(proper_best(g, a, x, y)[0]
                                   for x, y in combinations(out(g, a), 2))[1]
            restored += sum(s != t for s, t in mp.items())
        c, d = lifts
        # A protected edge f and a different protected edge g cannot combine
        # with an arbitrary exterior edge to separate the two child regions.
        for x, y in product(h[c], h[d]):
            r = h.copy()
            r.remove_edges_from([(c, x), (d, y)])
            assert nx.is_connected(r)
            assert not list(nx.bridges(r))
            cuts += 1
        for x, v, t in product(range(3), h[c], h[d]):
            path = choose(h, x, {c: v, d: t})
            assert nx.is_simple_path(h, path)
            assert path[0] == x and path[-1] in {0, 1, 2} - {x}
            assert not set(path[1:-1]) & {0, 1, 2}
            actual = []
            for i, q in enumerate(path):
                if q not in lifts:
                    actual.append(q)
                    continue
                a, mp = lifts[q]
                left, right = path[i - 1], path[i + 1]
                assert {c: v, d: t}[q] in (left, right)
                _, p = proper_best(g, a, mp[left], mp[right])
                actual.extend(p[int(mp[left] == left):len(p) - int(mp[right] == right)])
            assert nx.is_simple_path(g, actual)
            # The marked spoke of a branch need not be the common high
            # contact in arbitrary trials. Test the median exactly when it is.
            if all(min(proper_best(g, a, mp[vv], mp[u])[0] for u in mp if u != vv)
                   >= price[k] for k, vv in ((c, v), (d, t)) for a, mp in [lifts[k]]):
                assert nx.path_weight(g, actual, "cost") >= sum(price.values())
            count += 1
    print(f"128 generated nested graphs, suppressed contacts {restored}")
    print(f"Protected cut trials {cuts}, private weighted passage lifts {count}")


def trees():
    max_size = 0
    cases = nodes = 0
    for k in range(2, 8):
        d = log2(k)
        for _ in range(100):
            children = [[]]
            par = [-1]
            avail = [0]
            for i in range(1, rng.randint(2, 1000)):
                u = rng.choice(avail)
                children[u].append(i)
                if len(children[u]) == k:
                    avail.remove(u)
                children.append([])
                par.append(u)
                avail.append(i)
            n = len(par)
            for i in range(n):
                if len(children[i]) == 1:
                    children[i].append(len(children))
                    par.append(i)
                    children.append([])
            w = [1] * len(par)
            a = [1] * len(par)
            for i in reversed(range(n)):
                b = rng.randint(2, 10)
                for j in children[i]:
                    if children[j]:
                        b = max(b, sum(sorted((a[q] for q in children[j]))[-2:]))
                w[i] = max([b] + [w[j] for j in children[i]])
                a[i] = max([1] + [w[q] for j in children[i] for q in children[j]])
            mult = [1.0] * len(par)
            total = 0
            for i, ch in enumerate(children):
                if not ch:
                    assert mult[i] * k * w[0] ** (4*d) >= 1 - 1e-9
                    total += mult[i]
                    continue
                for j in ch:
                    mult[j] = mult[i] * ((a[j] / w[par[i]])**d if i else 1/k)
                assert sum(mult[j] for j in ch) <= mult[i] * (1 + 1e-9)
            assert total <= 1 + 1e-9 and n <= 2 * k * w[0]**(4*d)
            cases += 1
            nodes += n
            max_size = max(max_size, n)
    print(f"Tree factor tests {cases}, total real nodes {nodes}, largest {max_size}")


if __name__ == "__main__":
    atlas()
    nested()
    trees()
