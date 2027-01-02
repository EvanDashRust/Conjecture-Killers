"""Independent finite controls for TwoRails and ordered cuts in LogMesh."""
from collections import Counter
from itertools import product, combinations
from random import Random
import networkx as nx

rng = Random(649260)
info = Counter()


def metric(g):
    # For each possible geodesic site z, determine the maximum radius of
    # avoidance of z by a path with the specified ends.
    d = dict(nx.all_pairs_shortest_path_length(g))
    t = 0
    for z, heights in d.items():
        for r in range(t+1, max(heights.values())+1):
            far = g.subgraph(x for x, h in heights.items() if h >= r)
            if any(d[u][v] == heights[u]+heights[v]
                   for c in nx.connected_components(far) for u, v in combinations(c, 2)):
                t = r
            else:
                break
    return max(t, 1)


for g in nx.graph_atlas_g():
    if len(g) < 3 or len(g) > 6 or not nx.is_connected(g):
        continue
    d = dict(nx.all_pairs_shortest_path_length(g))
    oracle = 1
    for u, v in combinations(g, 2):
        choices = list(nx.all_simple_paths(g, u, v))
        for z in g:
            if d[u][v] == d[u][z] + d[z][v]:
                oracle = max(oracle, max(min(d[z][x] for x in p) for p in choices))
    assert metric(g) == oracle
    info["metric_atlas"] += 1

# Two rails. Compute the actual gap for the labelled complement path test,
# and check against actual exterior distances in the graph containing e.
for _ in range(120):
    b = rng.randrange(30, 51)
    f = nx.path_graph(b+1)
    for i in range(rng.randint(0, 6)):
        x = rng.randint(1, 5)
        y = b-rng.randint(1, 5)
        if rng.getrandbits(1):
            f.add_edge(x, y)
        else:
            nx.add_path(f, [x, b+1+i, y])
    prices = {len(p)-1 for p in nx.all_simple_paths(f, 0, b)}
    gap = b - max(prices - {b}, default=0)
    f.add_edge(0, b)
    T = metric(f)
    for j in range(10):
        i = rng.randrange(1, 6)
        left = (i, i+rng.randrange(2, 9))
        k = b-rng.randrange(1, 6)
        right = (k-rng.randrange(2, 9), k)
        rails = [left, right] if j % 2 else [left]
        if 2*sum(t-s for s, t in rails) >= gap:
            continue
        outside = {z for z in range(b+1) if not any(s < z < t for s, t in rails)}
        # Use the exterior and possible joins through off-P sites.
        D = f.subgraph(outside | set(range(b+1, max(f)+1)))
        c = nx.node_connected_component(D, 0)
        if not outside <= c:
            continue
        dist = nx.multi_source_dijkstra_path_length(f, c, weight=None)
        assert max(dist[i] for i in range(b+1)) <= 20*T
        info["physical_%d_rail" % len(rails)] += 1

# Arbitrary walks with crossing violations removed. Use a wider test than
# monotone rungs, allowing both positive prices and small actual inversions.
for case in range(700):
    q = rng.randint(1, 6)
    x = y = 0
    steps = []
    for _ in range(rng.randrange(10, 35)):
        x += rng.choice([0, 1, q, 5*q, 100*q])
        y += rng.choice([0, 1, q, 5*q, 100*q])
        pos = (x, y)
        if steps and rng.randrange(2) and x > steps[-1][0]:
            # The little inversion is legal only within the common price.
            test = (x, max(0, y - rng.randrange(1, 2*q+1)))
            if all((test[0]-s)*(test[1]-t) >= 0 or
                   abs(test[0]-s)+abs(test[1]-t) <= 2*q for s, t in steps):
                pos = test
        steps.append(pos)
    # Old perturbed points may have reduced y compared with the earlier list.
    contacts = sorted(set(steps))
    run = 0
    for a, b in contacts:
        run = max(run, b)
        assert 0 <= run-b <= 2*q
    info["ordered_lists"] += 1
    info["inversions"] += sum(b > d and a < c
                             for (a, b), (c, d) in combinations(contacts, 2))
    cuts = sorted({rng.choice(contacts)[rng.randrange(2)] for _ in range(5)})
    points = [(a, max(t for s, t in contacts if s <= a and (s < a or t <= b)))
              for a, b in contacts]
    for axis in range(2):
        for t in cuts:
            low = [i for i, p in enumerate(points) if p[axis] < t]
            high = [i for i, p in enumerate(points) if p[axis] > t]
            if low and high:
                assert max(low) < min(high)
                k = max(low)
                j = min(high)
                assert all(abs(contacts[i][axis]-t) <= 2*q for i in range(k+1, j))
                info["cut_brackets"] += 1

# Enumerate compressed visits of W against a fixed test rung, signed by
# distance on its rail from the rung tip. Consecutive P hits may switch
# rails, and may backtrack. A same-rail step pays full displacement.
for price in range(1, 6):
    for cost in range(1, 12):
        signs = [i for i in range(-18, 19) if abs(i) > cost+price]
        vertices = list(product((0, 1), signs))
        D = nx.Graph()
        D.add_nodes_from(vertices)
        for u, v in combinations(vertices, 2):
            a, x = u
            b, y = v
            if a == b and abs(x-y) > cost:
                continue
            if a != b and x*y < 0 and abs(x-y) > cost+price:
                continue
            D.add_edge(u, v)
        for c in nx.connected_components(D):
            assert len({x > 0 for _, x in c}) == 1
        info["walk_systems"] += 1
        info["possible_steps"] += D.number_of_edges()

# Direct cyclic four-jump reorder with all possible rotations of the cut
# point through the retained arcs. Long group spacings can be unequal.
for _ in range(250):
    width = [rng.randrange(8, 34) if i % 2 == 0 else rng.randrange(4, 60)
             for i in range(8)]
    v = [sum(width[:i]) for i in range(8)]
    n = sum(width)
    f = nx.cycle_graph(n)
    price = 0
    for a, b in [(0, 5), (1, 4), (2, 7), (3, 6)]:
        k = rng.randrange(0, 6)
        nx.add_path(f, [v[a]]+list(range(n+price, n+price+k))+[v[b]])
        price += k+1
    for i in range(0, 8, 2):
        f.remove_nodes_from(list(range(v[i]+1, v[i+1])))
    assert nx.is_connected(f) and all(deg == 2 for _, deg in f.degree())
    assert 0 < n-len(f) == sum(width[::2])-price
    for i in range(1, 8, 2):
        a, b = v[i], (v[i]+1) % n
        f.remove_edge(a, b)
        assert nx.shortest_path_length(f, a, b) == len(f)-1
        f.add_edge(a, b)
        info["physical_four_jumps"] += 1

for name in sorted(info):
    print(name, info[name])
assert all(info[s] for s in ("physical_1_rail", "physical_2_rail", "inversions"))
