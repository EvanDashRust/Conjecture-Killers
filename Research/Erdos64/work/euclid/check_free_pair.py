"""Synthetic branch cases, adversarial ties and direct physical cycle checks."""
from collections import Counter
from random import Random
import networkx as nx
from free_pair import free_pair

rng = Random(649310)
info = Counter()
minimum = 1


def fan(f, v, p, q):
    h = f.copy()
    new = object()
    h.add_edges_from([(p, new), (q, new)])
    ways = list(nx.node_disjoint_paths(h, v, new, cutoff=2))
    assert len(ways) == 2
    if ways[0][-2] != p:
        ways.reverse()
    route = ways[0][-2::-1] + ways[1][1:-1]
    assert route[0] == p and route[-1] == q and v in route
    assert nx.is_simple_path(f, route)
    return route


def test(g, weight=None):
    global minimum
    answer = free_pair(g, weight)
    info[answer["case"]] += 1
    p, q = answer["ends"]
    a, b = set(answer["left"]), set(answer["right"])
    assert not a & b and not (a | b) & {p, q}
    if weight is None:
        weight = {v: 1 for v in g}
    assert answer["mass"] == [sum(weight.get(v, 0) for v in group) for group in (a, b)]
    assert 512*min(answer["mass"]) >= sum(weight.values())
    minimum = min(minimum, min(answer["mass"])/sum(weight.values()))
    paths = []
    for side in (a, b):
        h = g.subgraph(side | {p, q}).copy()
        # Check vertex deletions, independently of the reported block sites.
        h.add_edge(p, q)
        assert nx.is_biconnected(h)
        h = g.subgraph(side | {p, q})
        chosen = [x for x in sorted(side) if weight.get(x, 0)]
        paths.append([fan(h, v, p, q) for v in rng.sample(chosen, min(3, len(chosen)))])
    for left in paths[0]:
        for right in paths[1]:
            circle = left+right[-2:0:-1]
            assert nx.is_simple_path(g, circle) and g.has_edge(circle[-1], p)
            info["physical_cycles"] += 1


for trial in range(5):
    n = 270+trial*13
    test(nx.cycle_graph(n))
    a = nx.path_graph(n)
    a.add_edges_from((i, i+2) for i in range(n-2))
    test(a)
    h = nx.Graph()
    for i in range(5):
        nx.add_path(h, [0]+list(range(2+i*70, 2+(i+1)*70))+[1])
    test(h)
    # A fan of weighted singletons with identical two contacts.
    test(nx.complete_bipartite_graph(2, n), {i: 1 for i in range(2, n+2)})
    # Contacts deliberately interspersed, no two tips required fixed.
    f = nx.path_graph(n)
    f.add_edge(0, n-1)
    for i in range(n, 2*n):
        f.add_edge(i, rng.randint(0, 39))
        f.add_edge(i, n-1-rng.randint(0, 39))
    test(f, {i: 1 for i in range(n, 2*n)})
    u = nx.path_graph(520)
    u.add_edges_from((i, i+4) for i in range(517) if i+4 < 520)
    for i in range(0, 510, 7):
        nx.add_path(u, [i, 520+i, i+2])
    test(u, {x: rng.randint(1, 2) for x in u})

for n in [256, 276, 321, 352]:
    # Construction from cycles by chord and ear insertions.
    for j in range(4):
        g = nx.cycle_graph(13+j)
        while len(g) < n:
            x, y = rng.sample(list(g), 2)
            length = min(rng.randint(1, 10), n-len(g))
            nx.add_path(g, [x]+list(range(len(g), len(g)+length))+[y])
        test(g)
        h = nx.Graph()
        order = list(g.edges)
        rng.shuffle(order)
        h.add_edges_from(order)
        test(h)
for k in sorted(info):
    print(k, info[k])
print("least observed fraction", round(minimum, 6))
assert all(info[x] for x in ("branches", "cross", "chain", "bypass"))
