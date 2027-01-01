"""Finite controls for shared_large_arms.md and shared_longest_rail.md."""
from collections import Counter, defaultdict
from random import Random
from itertools import combinations, product
import networkx as nx

rng = Random(11403086)
counts = Counter()


def case(t):
    # Arms at consecutive starts of one label have price <= gap/2.
    # Crossed comparisons below are physical paths, regardless of
    # whether the entire graph admits still longer cycles.
    G = nx.cycle_graph(t)
    starts = [0, 5, 11, 17]
    hubs = ["A", "B", "A", "B"]
    costs = {}
    for i, y in zip(starts, hubs):
        costs[i] = [2, 3]
        for p in costs[i]:
            arm = [i] + [(i, p, j) for j in range(1, p)] + [y]
            nx.add_path(G, arm)

    def travel(i, p):
        y = hubs[starts.index(i)]
        return [i] + [(i, p, j) for j in range(1, p)] + [y]

    def test(points, price):
        assert nx.is_simple_path(G, points)
        assert len(points)-1 == price
        counts['simple_routes'] += 1
        end = points[-1]
        back = list(range(end+1, t)) + [0]
        cycle = points + back
        assert len(set(cycle[:-1])) == len(cycle)-1
        assert all(G.has_edge(a, b) for a, b in zip(cycle, cycle[1:]))

    i, j, k, l = starts
    for p, q, r, s in product([2, 3], repeat=4):
        A = travel(i, p) + travel(k, r)[-2::-1]
        B = travel(j, q) + travel(l, s)[-2::-1]
        test(A + list(range(k+1, l+1)), p+r+l-k)
        test(list(range(i, j)) + B, j-i+q+s)
        test(A + list(range(k-1, j, -1)) + B, p+r+k-j+q+s)
        sa, sb = k-i-p-r, l-j-q-s
        sab = l-i-(k-j)-p-q-r-s
        assert sa + sb - sab == 2*(k-j)
        counts['crossed_identities'] += 1
        for x, z in [(i, k), (j, l)]:
            assert max(costs[x]) + max(costs[z]) <= min(z-x, t-z+x)
            for u, v in product(costs[x], costs[z]):
                assert x+u != z+v and x-u != z-v


def partition(n, colors):
    occurrences = defaultdict(list)
    for i, y in enumerate(colors):
        occurrences[y].append(i)
    previous = n
    for j in range(1, 7):
        index = [x * (1 << j) // n for x in range(n)]
        total, kept = 0, 0
        intervals = []
        for y, X in occurrences.items():
            bins = defaultdict(list)
            for i in X:
                bins[index[i]].append(i)
            kept += max(map(len, bins.values()))
            total += sum(len(Y)**2 for Y in bins.values()) / len(X)
            for Y in bins.values():
                if len(Y) < 2:
                    continue
                for i in Y:
                    z = max((Y[0], Y[-1]), key=lambda q: abs(q-i))
                    intervals.append((i, min(i, z), max(i, z), y))
        assert kept + 1e-7 >= total and total <= previous + 1e-7
        previous = total
        counts['collision_bounds'] += 1
        selected = []
        while intervals:
            i, a, b, y = max(intervals, key=lambda T: T[2] - T[1])
            overlaps = [(u, c, d, z) for u, c, d, z in intervals
                        if max(a, c) <= min(b, d)]
            assert len(overlaps) <= 3*(b-a)+3
            intervals = [(u, c, d, z) for u, c, d, z in intervals
                         if z != y and max(a, c) > min(b, d)]
            selected.append((a, b, y))
        assert all(y != z and min(b, d) < max(a, c)
                   for (a, b, y), (c, d, z) in combinations(selected, 2))
        counts['disjoint_spans'] += len(selected)


for t in range(20, 48):
    case(t)
for _ in range(50):
    m = rng.randint(150, 320)
    k = rng.randint(5, 40)
    partition(m, [rng.randrange(k) for _ in range(m)])
    partition(m, [x*k//m for x in range(m)])
    lo, hi = sorted(rng.sample(range(5, 75), 2))
    S = set(range(lo, hi+1))
    for _ in range(rng.randint(2, 12)):
        gain = rng.randint(0, hi-lo)
        S |= {x+gain for x in S}
        hi += gain
        assert S == set(range(lo, hi+1))
        counts['interval_updates'] += 1
for G in nx.graph_atlas_g():
    if len(G) < 3 or not nx.is_connected(G):
        continue
    Z = {0}
    d = nx.single_source_shortest_path_length(G, 0)
    for _ in range(8):
        U = {x for x in G if d[x] >= 2 and rng.randrange(2)}
        if not U:
            continue
        B = set(nx.node_boundary(G, U))
        J = G.subgraph(U | B)
        dist = nx.multi_source_dijkstra_path_length(J, B)
        for x in U:
            assert dist[x] <= d[x]-1
            counts['radius_reductions'] += 1
def check_power_image(m, entries, k=0, active=()):
    if k == len(entries):
        t = len(active)
        price = sum(x for i, x in active)
        for sign in [1, -1]:
            coords = {i + sign*x for i, x in active}
            assert len(coords) == t and all(1 <= y < m for y in coords)
        assert max(0, 2*t-m+3)**2 - 4 <= 8*price <= 4*t*(m-1-t)
        counts['on_cycle_images'] += 1
        return
    check_power_image(m, entries, k+1, active)
    i, x = entries[k]
    if all(i == j or not ispow(abs(j-i) + x + y) for j, y in active):
        check_power_image(m, entries, k+1, active + ((i, x),))


def ispow(t):
    return t >= 4 and t & (t-1) == 0


for m in range(5, 17):
    entries = [(i, x) for i in range(1, m) for x in (2, 4, 8)
               if x <= min(i, m-i) and not ispow(i+x) and not ispow(m-i+x)]
    check_power_image(m, entries)
for k in sorted(counts):
    print(k, counts[k])
