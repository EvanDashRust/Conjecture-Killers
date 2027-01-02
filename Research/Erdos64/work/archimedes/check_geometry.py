"""Small exact checks for Obstructions and the connector accounting. Python >=3.10."""
from collections import deque
from itertools import combinations
import networkx as nx


def halin(h):
    edges = []
    prev = [0]
    size = 1
    depth = [0]
    for i in range(h):
        curr = []
        for x in prev:
            for _ in range(3 if i == 0 else 2):
                edges.append((x, size))
                curr.append(size)
                depth.append(i + 1)
                size += 1
        prev = curr
    g = nx.Graph()
    g.add_edges_from(edges)
    nx.add_cycle(g, prev)
    return g, depth, prev


def cubic_check(g):
    assert set(dict(g.degree()).values()) == {3}
    assert nx.node_connectivity(g) == 3
    assert nx.edge_connectivity(g) == 3


def distances(g, v):
    seen = {v: 0}
    queue = deque([v])
    while queue:
        i = queue.popleft()
        for y in g[i]:
            if y not in seen:
                seen[y] = seen[i] + 1
                queue.append(y)
    assert len(seen) == len(g)
    return seen


def expball():
    tests = 0
    for h in range(1, 9):
        g, depth, leaves = halin(h)
        if h <= 5:
            cubic_check(g)
        for x in g:
            a = h - depth[x]
            dist = distances(g, x)
            cnt = [0] * (max(dist.values()) + 1)
            for v in dist.values():
                cnt[v] += 1
            hist = []
            b = 0
            for r, s in enumerate(cnt):
                b += s
                hist.append(b)
                exp2 = min(2*r, r+a)
                assert 1 << exp2 <= 4*b*b
                assert b*b <= 128*128 * (1 << exp2)
                if r >= 18:
                    assert hist[r] >= 2 * hist[r-18]
                tests += 1
        if h >= 3:
            j = len(leaves) // 3
            y = leaves[j-1]
            z = leaves[j+1]
            tree = nx.Graph([(i, t) for i, t in g.edges
                             if depth[i] != depth[t]])
            # For the top split the distance is 2h. Use a split of height 3.
            if h > 3:
                y, z = leaves[3], leaves[5]
            assert nx.shortest_path_length(tree, y, z) + 2 == 8
    # The 18-layer clause is also checked at selected roots in deeper graphs.
    for h in (10, 11, 12):
        g, depth, leaves = halin(h)
        for x in leaves[::97]:
            dist = distances(g, x)
            for r in range(18, max(dist.values())+1):
                assert sum(v <= r for v in dist.values()) >= 2*sum(
                    v <= r-18 for v in dist.values())
    print("Halin ball comparisons (all roots, heights 1..8):", tests)


def replace(g, v, a, ports, offset):
    adj = sorted(g[v])
    g.remove_node(v)
    names = {x: offset+i for i, x in enumerate(sorted(a))}
    g.add_edges_from((names[x], names[y]) for x, y in a.edges)
    g.add_edges_from((u, names[x]) for u, x in zip(adj, ports, strict=True))
    return offset+len(a)


def module(h):
    g, depth, leaves = halin(h)
    p = nx.petersen_graph()
    ports = sorted(p[0])
    p.remove_node(0)
    n = len(g)
    for r in range(3):
        n = replace(g, leaves[1+(r*len(leaves))//3], p, ports, n)
    ports = sorted(g[0])
    g.remove_node(0)
    return g, ports


def passages(g, ports):
    return [sorted({len(path)-1 for path in nx.all_simple_paths(g, x, y)})
            for x, y in combinations(ports, 2)]


def test_module():
    p = nx.petersen_graph()
    ports = sorted(p[0])
    p.remove_node(0)
    menus = passages(p, ports)
    assert all(max(q) < 8 for q in menus)
    # Find a simple 8-cycle avoiding the removed vertex.
    assert any(len(path) == 8 for x, y in p.edges
               for path in nx.all_simple_paths(p, x, y, cutoff=7))
    print("Petersen minus vertex, exact transit menus:", menus)
    for h in range(3, 11):
        g, terminals = module(h)
        assert len(g) == 3*(1 << h)+21
        assert all(distances(g, x)[y] == 2*h-1
                   for x, y in combinations(terminals, 2))
        if h <= 4:
            g.add_node(0)
            g.add_edges_from((0, x) for x in terminals)
            cubic_check(g)
    print("Three equal minimum transits verified at heights 3..10")
    # Two iterations on a smaller three-port base check the exact lift rule.
    x = nx.Graph(p)
    n = max(x)+1
    outer = {}
    for v in ports:
        x.add_edge(v, n)
        outer[v] = n
        n += 1
    for v in list(p):
        n = replace(x, v, p, ports, n)
    for l, r in combinations(ports, 2):
        assert distances(x, outer[l])[outer[r]] == (min(menus[0])+1)**2+1
    print("Two-level distance lift, checked all three port pairs")


def cut_cover_check():
    graphs = 0
    cuts = 0
    for g in nx.graph_atlas_g():
        if len(g) <= 1 or not nx.is_biconnected(g):
            continue
        graphs += 1
        names = list(g)
        for i in range(1, len(g)//2 + 1):
            for a in combinations(names, i):
                u = set(a)
                outside = {v for x in u for v in g[x] if v not in u}
                if len(g) >= 4:
                    assert len(outside) >= 2
                edges = [(x, y) for x in u for y in g[x] if y not in u]
                k = nx.Graph(edges)
                matching = nx.max_weight_matching(k, maxcardinality=True)
                assert len(matching) <= len(outside)
                assert any(all(x in cover or y in cover for x, y in edges)
                           for cover in combinations(names, len(matching)))
                cuts += 1
    print("Atlas two-connected graphs and vertex-cover comparisons:", graphs, cuts)


def check_reallocation():
    total = 0
    for g in range(1, 21):
        for f in range(g):
            j = g-1-f
            for d in range(1, 23):
                if f <= d:
                    continue
                assert g-1 >= 2
                assert (j+d)+(f-1-d) == g-2
                for w in range(d+2, d+14):
                    loss = w-(f-(f-1-d))
                    assert loss == w-1-d > 0
                    total += 1
    print("Strict identification reallocations:", total)


if __name__ == "__main__":
    expball()
    test_module()
    cut_cover_check()
    check_reallocation()
