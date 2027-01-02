"""Physical tail tests, component coloring and two-end price cancellation."""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(649315)
counts = Counter()


def step(a, b):
    d = 1 if a <= b else -1
    return list(range(a, b+d, d))


def color_bounds(weights):
    # Check the conditional expectation rule with both groups possibly
    # requesting the very same components.
    a, b = map(sum, zip(*weights))
    if not min(a, b) or max(max(u, v) for u, v in weights)*4 > max(a, b):
        return
    x, y = a, b
    for u, v in weights:
        if (x+u)*(y-v) >= (x-u)*(y+v):
            x, y = x+u, y-v
        else:
            x, y = x-u, y+v
    assert 16*(x//2)*(y//2) >= 3*a*b
    assert 16*min(x*b, y*a) >= 6*a*b
    counts["color_arrays"] += 1


for n in range(10, 36):
    for _ in range(50):
        color_bounds([(rng.randint(0, 4), rng.randint(0, 4)) for j in range(n)])

# In a cycle, every connected cut has just two interfaces. Attach eight
# distinct open components to each edge, with two path choices in each.
size = 4096
g = nx.cycle_graph(size)
for j in range(8*size):
    x, y = j//8, (j//8+1) % size
    a = size+2*j
    nx.add_path(g, [x, a, a+1, y])
    g.add_edge(x, a+1)
assert 16*1024 < 8*size and 1*32768 <= 8*size
half = size//2


def lifted(j, reverse, bit):
    x, y = j//8, j//8+1
    a = size+2*j
    body = [x]+([a] if bit else [])+[a+1, y % size]
    if not reverse:
        return step(0, x)[:-1]+body+step(y, half)[1:]
    result = step(half, x)[:-1]+body+list(range(y+1, size))
    if y < size:
        result.append(0)
    return result[::-1]


for j in [0, 8*half-1]+[rng.randrange(8*half) for _ in range(12)]:
    l = rng.randrange(8*half, 8*size)
    for d1, d2 in product(range(2), repeat=2):
        p = lifted(j, False, d1)
        q = lifted(l, True, d2)
        cycle = p+q[-2:0:-1]
        assert nx.is_simple_path(g, cycle) and g.has_edge(cycle[-1], cycle[0])
        assert len(cycle) == size+2+d1+d2
        counts["whole_label_lifts"] += 1

# Higher load. Stars on both sides are spine trees. End multiplicities
# can be concentrated at either centroid.
for _ in range(80):
    n = rng.randint(5, 16)
    f = nx.Graph([(0, n)])
    for i in range(1, n):
        f.add_edge(rng.randrange(i), i)
        f.add_edge(n+rng.randrange(i), n+i)
    records = [tuple([rng.randrange(n), n+rng.randrange(n)]) for _ in range(60)]
    hubs, covers = [], []
    for col in range(2):
        t = f.subgraph(range(n*col, n*(col+1))).copy()
        for hub in t:
            parts = list(nx.connected_components(t.subgraph(set(t)-{hub})))
            if all(2*sum(r[col] in c for r in records) <= len(records) for c in parts):
                break
        else:
            raise AssertionError("no centroid")
        hubs.append(hub)
        hit = {hub}
        for c in parts:
            if 4*sum(r[col] in (hit-{hub}) for r in records) >= len(records):
                break
            hit |= c
        covers.append((hit, (set(t)-hit) | {hub}))
    groups = {(x, y): [r for r in records if r[0] in covers[0][x] and r[1] in covers[1][y]]
              for x, y in product(range(2), repeat=2)}
    x = next(i for i in (0, 1) if 8*min(len(groups[0, i]), len(groups[1, 1-i])) >= len(records))
    for j in range(4):
        choices = [rng.choice(groups[0, x]), rng.choice(groups[1, 1-x])]
        paths = []
        toll = 0
        for idx, (a, b) in enumerate(choices):
            l = nx.shortest_path(f, hubs[0], a)
            r = nx.shortest_path(f, b, hubs[1])
            toll += len(l)+len(r)-2
            z = 2*n+idx
            h = f.copy()
            nx.add_path(h, [a, z, b])
            paths.append(l+[z]+r)
            assert nx.is_simple_path(h, paths[-1])
        assert set(paths[0]) & set(paths[1]) == set(hubs) and toll <= 2*n-2
        counts["two_tree_lifts"] += 1

# Single component with all contacts in a given order. Give each tail
# its own price, and enumerate all actual proper paths. Even if the prices
# are synthetic, the cancellation must use the actual opposite endpoint.
for t in range(3, 9):
    for _ in range(40):
        n = rng.randint(3, 8)
        f = nx.path_graph(n)
        for i in range(t):
            f.add_edge(n+i, rng.randrange(n))
            if rng.getrandbits(1):
                f.add_edge(n+i, rng.randrange(n))
        u = set(range(n))
        labels = list(range(n, n+t))
        pre = {x: rng.randint(1, 90) for x in labels}
        post = {x: rng.randint(1, 90) for x in labels}
        all_values = set()
        direct = {}
        for x, y in combinations(labels, 2):
            direct[x, y] = list(nx.all_simple_paths(f.subgraph(u | {x, y}), x, y))
            all_values.update(pre[x]+len(p)-1+post[y] for p in direct[x, y])
        diff = {a-b for a in all_values for b in all_values}
        for a, b in zip(labels, labels[1:]):
            p = max(direct[a, b], key=len)
            m = len(p)-1
            for i, v in enumerate(p[1:-1], 1):
                for c in set(labels)-{a, b}:
                    h = f.subgraph((u-set(p)) | {v, c})
                    if not nx.has_path(h, v, c):
                        continue
                    correction = post[a]-post[b] if c < a else pre[a]-pre[b]
                    assert 2*i-m+correction in diff
                    counts["tail_cancellations"] += 1

# Nonconsecutive countercontrol, with a real completed support and
# ordered labels 1,2,3. Label 2 has a two-step suffix through 4.
h = nx.Graph([(0, 1), (0, 2), (0, 3), (1, 5), (2, 4), (4, 5), (3, 5), (0, 5)])
assert nx.is_biconnected(h)
tails = {1: [1, 5], 2: [2, 4, 5], 3: [3, 5]}
arms = {1: [1, 6, 7], 2: [2, 8, 9, 7], 3: [3, 10, 11, 12, 7]}
for path in arms.values():
    nx.add_path(h, path)
actual = []
for a, b in combinations((1, 2, 3), 2):
    path = [0]+arms[a]+arms[b][-2:0:-1]+tails[b]
    assert nx.is_simple_path(h, path)
    actual.append(len(path)-1)
diff = {x-y for x in actual for y in actual}
test = 2*2-6  # Both outside corrections vanish.
assert actual == [8, 8, 9] and test not in diff
print("nonconsecutive", actual, test)
for key in sorted(counts):
    print(key, counts[key])
