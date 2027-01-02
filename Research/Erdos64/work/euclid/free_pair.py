"""Construct the two supports of FreePair. Input is a JSON edge list with
optional nonnegative integer vertex weights keyed by integer vertex names.
"""
from collections import defaultdict
import json
import sys
import networkx as nx


def median(values):
    total = sum(w for v, w in values)
    seen = 0
    for v, w in sorted(values):
        seen += w
        if 2*seen >= total:
            return v
    raise ValueError("empty distribution")


def colored_fans(g, c, pos, side, weight):
    # Each new color node represents the final step (not an interior use).
    choices = {}
    f = g.subgraph(c).copy()
    red, blue, goal = object(), object(), object()
    f.add_edges_from([(red, goal), (blue, goal)])
    for z in sorted(c):
        for v in g[z]:
            if v in c:
                continue
            color = red if side(pos[v]) else blue
            f.add_edge(z, color)
            choices[z, color] = pos[v]
    targets = {k: {v for (_, color), v in choices.items() if color is k}
               for k in (red, blue)}
    if all(len(t) == 1 for t in targets.values()):
        x, y = min(targets[red]), min(targets[blue])
        for z in sorted(c):
            if weight[z]:
                yield z, x, y
        return
    helper = nx.algorithms.connectivity.build_auxiliary_node_connectivity(f)
    residual = nx.algorithms.flow.build_residual_network(helper, "capacity")
    for z in sorted(c):
        if not weight[z]:
            continue
        routes = list(nx.node_disjoint_paths(f, z, goal, cutoff=2,
                                            auxiliary=helper, residual=residual))
        assert len(routes) == 2
        tips = {p[-2]: choices[p[-3], p[-2]] for p in routes}
        yield z, tips[red], tips[blue]


def through(g, p, q, support):
    # Independent check of all through sites using the added closing edge.
    h = g.subgraph(set(support) | {p, q}).copy()
    h.add_edge(p, q)
    block = next(c for c in nx.biconnected_components(h) if p in c and q in c)
    return set(block) - {p, q}


def free_pair(g, weights=None):
    if (g.is_directed() or g.is_multigraph() or len(g) < 3 or
            nx.number_of_selfloops(g) or not nx.is_biconnected(g)):
        raise ValueError("need a simple 2-connected graph")
    weights = dict.fromkeys(g, 1) if weights is None else weights
    weight = {v: weights.get(v, 0) for v in g}
    total = sum(weight.values())
    if (not all(isinstance(x, int) for x in weight.values()) or
            min(weight.values()) < 0 or total <= 0 or max(weight.values())*256 > total):
        raise ValueError("use nonnegative integer masses with positive total and max <= total/256")

    def answer(kind, p, q, a, b):
        left = a - {p, q}
        right = b - {p, q}
        assert p != q and not left & right
        A, B = through(g, p, q, left), through(g, p, q, right)
        mass = [sum(weight[x] for x in sub) for sub in (A, B)]
        assert 512*min(mass) >= total
        return dict(case=kind, ends=[p, q], mass=mass, total=total,
                    left=sorted(A), right=sorted(B))

    root = next(iter(g))
    tree = nx.dfs_tree(g, root)
    mass = {}
    for v in nx.dfs_postorder_nodes(tree, root):
        mass[v] = weight[v]+sum(mass[x] for x in tree[v])
    P = [root]
    while tree[P[-1]]:
        kids = sorted(tree[P[-1]], key=mass.get, reverse=True)
        if len(kids) > 1 and mass[kids[1]]*256 >= total:
            u = P[-1]
            pos = {v: i for i, v in enumerate(P)}
            rows = []
            for child in kids[:2]:
                c = nx.descendants(tree, child) | {child}
                tips = [(j, weight[z]) for z, j, _ in colored_fans(
                    g, c, pos, lambda a: a < len(P)-1, weight)]
                rows.append((median(tips), c))
            (q, a), (_, b) = sorted(rows, key=lambda row: row[0])
            return answer("branches", u, P[q], a | set(P[:q]), b | set(P[q+1:-1]))
        P.append(kids[0])

    pos = {v: i for i, v in enumerate(P)}
    parts = list(nx.connected_components(g.subgraph(set(g)-set(P))))
    loads = [0]*len(P)
    project = [weight[v] for v in P]
    hull = []
    links = [(min(pos[u], pos[v]), max(pos[u], pos[v]), -1)
             for u, v in g.edges if u in pos and v in pos and abs(pos[u]-pos[v]) > 1]
    for i, sites in enumerate(parts):
        feet = {pos[w] for v in sites for w in g[v] if w in pos}
        x, y = min(feet), max(feet)
        assert x < y
        val = sum(weight[v] for v in sites)
        assert val*256 < total
        loads[x] += val
        loads[y] -= val
        project[x] += val
        hull.append((x, y))
        links.append((x, y, i))
    load = 0
    for cut, change in enumerate(loads):
        load += change
        if load*20 < total:
            continue
        rows = []
        for i, (l, r) in enumerate(hull):
            if l <= cut < r:
                for z, x, y in colored_fans(g, parts[i], pos, lambda a: a <= cut, weight):
                    rows.append((x, y, weight[z], i))
        p = median([(x, w) for x, _, w, _ in rows])
        q = median([(y, w) for _, y, w, _ in rows])
        for sign in (1, -1):
            ca, cb = defaultdict(int), defaultdict(int)
            for x, y, w, i in rows:
                if x <= p and sign*(y-q) <= 0:
                    ca[i] += w
                if x >= p and sign*(y-q) >= 0:
                    cb[i] += w
            if 4*min(sum(ca.values()), sum(cb.values())) >= load:
                break
        else:
            raise AssertionError("no opposite quadrants")
        # Use the full tied weights. A tie can count for only the selected
        # color, since coloring applies to entire off-path components.
        a, b = set(P[:p]), set(P[p+1:cut+1])
        (a if sign == 1 else b).update(P[cut+1:q])
        (b if sign == 1 else a).update(P[q+1:])
        x, y = sum(ca.values()), sum(cb.values())
        for i in sorted(set(ca) | set(cb)):
            # Increment of twice each conditional mean. The within-component
            # correction for still uncolored components is common to both.
            paint = (x+ca[i])*(y-cb[i]) >= (x-ca[i])*(y+cb[i])
            x += ca[i] if paint else -ca[i]
            y += -cb[i] if paint else cb[i]
            (a if paint else b).update(parts[i])
        return answer("cross", P[p], P[q], a, b)

    def interior(l, r):
        part = set(P[l:r+1])
        for i, (x, y) in enumerate(hull):
            if l <= x and y <= r:
                part.update(parts[i])
        return part

    def link_sites(i):
        return parts[i] if i >= 0 else set()

    cumulative = [0]
    for x in project:
        cumulative.append(cumulative[-1]+x)
    for l, r, i in links:
        if 5*(cumulative[r+1]-cumulative[l]) >= 2*total:
            j = median([(s, project[s]) for s in range(l, r+1)])
            return answer("bypass", P[l], P[j], interior(l, j),
                          interior(j, r) | link_sites(i))

    # Greedy cover of internal sites by open link spans. A predecessor
    # cannot span the new left endpoint or the middle link was unnecessary.
    links.sort()
    selected = []
    at, z = 0, 1
    while z < len(P)-1:
        current = None
        while at < len(links) and links[at][0] < z:
            if current is None or current[1] < links[at][1]:
                current = links[at]
            at += 1
        assert current and z < current[1]
        z = current[1]
        selected.append(current)
    i = median(list(enumerate(project)))
    idx = next(j for j, (l, r, _) in enumerate(selected) if l < i < r)
    assert 0 < idx < len(selected)-1
    _, q, a = selected[idx]
    p, _, b = selected[idx+1]
    return answer("chain", P[p], P[q], interior(0, p) | link_sites(a),
                  interior(q, len(P)-1) | link_sites(b))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python -B free_pair.py graph.json")
    with open(sys.argv[1], encoding="utf-8") as stream:
        data = json.load(stream)
    graph = nx.Graph()
    graph.add_edges_from(data["edges"])
    weights = {int(v): w for v, w in data["weights"].items()} if "weights" in data else None
    print(json.dumps(free_pair(graph, weights), sort_keys=True))
