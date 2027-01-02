"""Independent enumeration of the star controls and the private inequality rule."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

import networkx as nx

out = Counter()
rng = Random(649337)


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def old_arms(state):
    # 0 unchanged, 1 P switch, 2 X switch. Port 2i is p_i.
    g = nx.Graph()
    m = len(state)
    s, y = -2, -1
    for i, value in enumerate(state):
        p, c = 2*i, 2*i+1
        v, b = p+2*m, c+2*m
        if value:
            h, z = (s, y) if value == 1 else (y, s)
            g.add_edges_from([(p, h), (c, z)])
        else:
            g.add_edges_from([(s, v), (v, b), (b, y), (v, p), (b, c)])
    return g


def inventory(m, power, extra):
    q = 2*m-2
    a = {0: 1, q-1: 1, q: -1, q+1: m}
    for i in range(m-2):
        a[2*i+1] = i+2
        a[2*i+2] = -i-2
    full = {(i, j) for i, j in combinations(range(2*m), 2) if a[i] == -a[j]}
    assert len(full) == m
    spokes = defaultdict(list)
    if extra:
        data = [(x, y, 2) for x, y in sorted(full)]
        for i in range(m):
            for x, y in product((0, 1), repeat=2):
                data.append((2*i+x, 2*((i+1) % m)+y, 3))
        for t, (x, y, e) in enumerate(data, start=1):
            spokes[x].append(power//2-1+16*t)
            spokes[y].append(power//2-1-16*t-(e-2))
        assert min(map(len, spokes.values())) >= 4
    else:
        for x in sorted(a):
            spokes[x].append(power//2-1+8*a[x])
    costs = defaultdict(Counter)
    for x in range(2*m):
        for i, j in combinations(spokes[x], 2):
            assert not dyadic(i+j)
            out['same_port_cycles'] += 1
    for x, y in combinations(range(2*m), 2):
        for i, j in product(spokes[x], spokes[y]):
            costs[x, y][i+j] += 1
    out['spokes'] += sum(map(len, spokes.values()))
    return costs, full


def test_center(m, power, extra):
    costs, full = inventory(m, power, extra)
    clean = Counter()
    clauses = Counter()
    violation = Counter()
    for state in product(range(3), repeat=m):
        g = old_arms(state)
        assert all(len(c) == 6 for c in nx.simple_cycles(g))
        # All simple cycles through center correspond to one simple port path
        # off the center and one unordered choice of its two private spokes.
        bad = set()
        for x in range(2*m):
            stack = [(x, {x})]
            while stack:
                v, used = stack.pop()
                if x < v < 2*m:
                    length = len(used)-1
                    assert 2 <= length <= 9
                    for c, n in costs[x, v].items():
                        out['physical_star_cycles'] += n
                        if dyadic(c+length):
                            assert c+length == power
                            bad.add((x, v))
                for u in g[v]:
                    if u not in used:
                        stack.append((u, used | {u}))
        selected = tuple(int(bool(v)) for v in state)
        if not bad:
            clean[selected] += 1
        if all(selected):
            assert bad and bad <= full
            for x, y in bad:
                key = x, y, state[x//2], state[y//2]
                clauses[key] += 1
                if len(bad) == 1:
                    violation[key] += 1
        elif extra:
            assert bool(bad) == any(selected)
        out['assignments'] += 1
    assert len(clauses) == 2*m and clauses.keys() == violation.keys()
    out['indispensable_clauses'] += len(clauses)
    for selected in product((0, 1), repeat=m):
        starts = sum(a > b for a, b in zip(selected, selected[-1:]+selected[:-1]))
        want = 0 if all(selected) or extra and any(selected) else 2**starts
        assert clean[selected] == want
        out['choices_of_subset'] += 1


for m in (5, 6, 7):
    for extra in (False, True):
        power = 1 << ((512 if extra else 64)*m-1).bit_length()
        test_center(m, power, extra)


def matching(seq):
    if not seq:
        yield []
        return
    first, *rest = seq
    yield from matching(rest)
    for x in rest:
        for sub in matching([v for v in rest if v != x]):
            yield [(first, x)]+sub


def private_test(m, path, cycle):
    marked = set(path)
    b = list(zip(path, path[1:]))
    if cycle:
        b.append((path[-1], path[0]))
    paired = [(2*i, 2*i+1) for i in range(m)]
    for rest in matching(sorted(set(range(2*m))-marked)):
        # Components outside the exception, including old matching edges.
        g = nx.Graph()
        g.add_edges_from(paired+rest)
        ok = True
        for cc in nx.connected_components(g):
            contacts = sorted(cc & marked)
            assert len(contacts) <= 2
            if len(contacts) == 2:
                i, j = (path.index(v) for v in contacts)
                if (i-j) % 2 == 0:
                    ok = False
        g.add_edges_from(b)
        assert nx.is_bipartite(g) == ok
        out['join_checks'] += 1
        out['inconsistent'] += not ok


for m in (3, 4, 5):
    for _ in range(160):
        size = rng.choice([3, 4])
        path = rng.sample(range(2*m), size)
        if all((x-y) % 2 for x, y in zip(path, path[2:])):
            private_test(m, path, size == 4 and bool(rng.randrange(2)))

for j in range(2, 26):
    t = 2**j
    r = t-1
    assert r*(t-2)+3*(r-1) == t*t-4
    assert dyadic(2*(t*t-4)+8)
    out['alternating_prices'] += 1

# Equal or different offsets. Each occurrence selects only the stated legs.
for p, q, r, u in product((0, 1), repeat=4):
    near = (p, q)
    far = (1-p, 1-q)
    hubs = (far[0] if r else near[0], far[1] if u else near[1])
    offset = 4+r+u
    if hubs[0] != hubs[1]:
        assert (offset % 2 == 0) == (p != q)
        out['opposite_hubs'] += 1
    else:
        out['same_hub_closures'] += 1
print(dict(sorted(out.items())))
