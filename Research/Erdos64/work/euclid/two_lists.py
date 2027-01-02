"""Produce and certify a free pair for two independently specified lists."""
from collections import defaultdict
from itertools import chain
import json
import sys
import networkx as nx
from free_pair import free_pair, median, through


def ordering(f, p, q):
    """An st order by open ears in the completed support."""
    acc = list(nx.shortest_path(f, p, q))
    while len(acc) < len(f):
        remaining = set(f)-set(acc)
        c = nx.node_connected_component(f.subgraph(remaining), min(remaining))
        neighbors = set(nx.node_boundary(f, c))
        ends = [v for v in acc if v in neighbors]
        a, b = ends[0], ends[-1]
        assert a != b
        r = next(x for x in f[a] if x in c)
        s = next(x for x in f[b] if x in c)
        ear = nx.shortest_path(f.subgraph(c), r, s)
        i = acc.index(a)+1
        acc[i:i] = ear
    return acc


def split_lists(g, red, blue, initial=None):
    """Use integer weights. 'initial' permits an explicit red support pair."""
    rw = {v: red.get(v, 0) for v in g}
    bw = {v: blue.get(v, 0) for v in g}
    sr, sb = sum(rw.values()), sum(bw.values())
    if (min(sr, sb) <= 0 or max(rw.values())*2048 > sr or max(bw.values())*8 > sb
            or any(not isinstance(x, int) or x < 0 for x in chain(rw.values(), bw.values()))):
        raise ValueError("use nonnegative integer masses of positive sum, max shares 1/2048, 1/8")
    if initial is None:
        initial = free_pair(g, red)
    p, q = initial["ends"]
    a = through(g, p, q, initial["left"])
    b = through(g, p, q, initial["right"])
    assert p != q and not (a & b) and nx.is_biconnected(g)
    assert all(sum(rw[v] for v in part)*512 >= sr for part in (a, b))

    def certify(name, p, q, first, second):
        first, second = first-{p, q}, second-{p, q}
        assert not first & second
        left = through(g, p, q, first)
        right = through(g, p, q, second)
        r, z = sum(rw[v] for v in left), sum(bw[v] for v in right)
        assert 16384*r >= sr and 32*z >= sb
        return {"case": name, "ends": [p, q], "red": sorted(left), "blue": sorted(right),
                "mass": [r, z], "total": [sr, sb]}

    outside = set(g)-a-b-{p, q}
    first = through(g, p, q, outside | a)
    if 8*sum(bw[v] for v in first) >= sb:
        return certify("first", p, q, b, first)
    second = through(g, p, q, outside | b)
    if 8*sum(bw[v] for v in second) >= sb:
        return certify("second", p, q, a, second)

    # A marker left outside both through sets forces a crossing. In its
    # component one can require any one A contact, by a two-fan to that
    # contact and the remaining labels. The other tip must be strictly in B.
    blue_entry = defaultdict(int)
    for component in nx.connected_components(g.subgraph(outside)):
        val = sum(bw[v] for v in component-first-second)
        if val:
            labels = set(nx.node_boundary(g, component))
            assert labels & a and labels & b
            blue_entry[min(labels & a)] += val
    assert 2*sum(blue_entry.values()) >= sb
    f = g.subgraph(a | {p, q})
    order = ordering(f, p, q)
    mid = median([(i, rw[v]) for i, v in enumerate(order) if v in a])
    if 2*sum(blue_entry[v] for v in order[mid:]) < sum(blue_entry.values()):
        p, q = q, p
        order.reverse()
        mid = len(order)-1-mid
    prefix, suffix = order[:mid], order[mid:]
    position = {v: i for i, v in enumerate(order)}
    land = {v: v for v in suffix}
    for v in prefix[:0:-1]:
        land[v] = land[next(x for x in f[v] if position[x] > position[v])]
    red_entry = defaultdict(int)
    for v in prefix[1:]:
        red_entry[land[v]] += rw[v]
    assert 2048*sum(red_entry.values()) >= sr
    assert 4*sum(blue_entry[v] for v in suffix) >= sb

    tree = nx.dfs_tree(g.subgraph(suffix), q)
    below = {}
    for v in nx.dfs_postorder_nodes(tree, q):
        below[v] = red_entry[v]+sum(below[z] for z in tree[v])
    y = q
    while True:
        w = next((v for v in tree[y] if 2*below[v] > below[q]), None)
        if w is None:
            break
        y = w
    bare = tree.to_undirected()
    bare.remove_node(y)
    x = sum(red_entry[v] for v in suffix)+red_entry[y]
    z = sum(blue_entry[v] for v in suffix)+blue_entry[y]
    left, right = set(prefix), b | outside
    for comp in nx.connected_components(bare):
        r = sum(red_entry[v] for v in comp)
        d = sum(blue_entry[v] for v in comp)
        assert 2*r <= below[q]
        paint = (x+r)*(z-d) >= (x-r)*(z+d)
        x += r if paint else -r
        z += -d if paint else d
        (left if paint else right).update(comp)
    return certify("opposite", p, y, left, right)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python -B two_lists.py graph.json")
    with open(sys.argv[1], encoding="utf-8") as stream:
        data = json.load(stream)
    graph = nx.Graph()
    graph.add_edges_from(data["edges"])
    weights = [{int(v): w for v, w in data[name].items()} for name in ("red", "blue")]
    print(json.dumps(split_lists(graph, *weights), sort_keys=True))
