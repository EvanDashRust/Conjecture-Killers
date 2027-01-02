"""Parity and physical lifting in LogMesh section 6. No assumed gap."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
import networkx as nx

rng = Random(649250)
cnt = Counter()


def span(a, b):
    step = 1 if a <= b else -1
    return list(range(a, b + step, step))


def enumerated(default, dest):
    """Use degrees and connectivity, including loops and parallel segments."""
    k = max(default) + 1
    for bits in range(1 << len(default)):
        lists = [[] for _ in range(k)]
        for i, h in enumerate(default):
            lists[dest[i] if bits >> i & 1 else h].append(i)
        if any(len(lists[h]) != (1 if h in (0, k-1) else 2) for h in range(k)):
            continue
        left, seen, route = 0, {0}, []
        while left != k-1:
            i = lists[left].pop()
            j = i ^ 1
            right = dest[j] if bits >> j & 1 else default[j]
            if right in seen:
                break
            lists[right].remove(j)
            route.append((left, i, j, right))
            left = right
            seen.add(left)
        if len(route) == k-1:
            yield bits, route


def independent(default, dest):
    """Direct segment orders and orientations. Used on the complete small domain."""
    m = len(default) // 2
    ways = [set(pair) for pair in zip(default, dest)]
    total = set()
    for order in permutations(range(m)):
        for rev in product(range(2), repeat=m):
            mids = [2*i + r for i, r in zip(order, rev)]
            if 0 not in ways[mids[0]] or m not in ways[mids[-1] ^ 1]:
                continue
            for internal in permutations(range(1, m)):
                ends = (0,) + internal + (m,)
                which = [None] * (2*m)
                for i, a, b in zip(mids, ends, ends[1:]):
                    which[i], which[i ^ 1] = a, b
                if all(c in w for c, w in zip(which, ways)):
                    mask = sum(1 << i for i, c in enumerate(which) if c != default[i])
                    assert mask not in total
                    total.add(mask)
    return total


def check(k, dest):
    d = tuple(j for i in range(k-1) for j in (i, i+1))
    assert all(a != b for a, b in zip(d, dest))
    lifts = list(enumerated(d, dest))
    assert len(lifts) >= 2 and len(lifts) % 2 == 0
    if k <= 4:
        assert independent(d, dest) == {m for m, _ in lifts}
    cnt["systems"] += 1
    cnt["assignments"] += 1 << len(d)
    cnt["spanning"] += len(lifts)
    # Closed integer hub intervals and genuine stubs on the old path.
    first = [i*151 for i in range(k)]
    last = [x+rng.randint(1, 6) for x in first]
    end = last[-1]
    start = [first[h]-59 if i % 2 else last[h]+59 for i, h in enumerate(d)]
    g = nx.path_graph(end+1)
    # Exterior of the label test. Each virtual endpoint is a different label.
    g.add_edge(0, end)
    group = [(h, rng.randrange(2)) for h in dest]
    members = defaultdict(list)
    for i, j in enumerate(group):
        members[j].append(i)
    goal, routes, true = {}, {}, {}
    colors = {0: 0, end: k-1}
    total_price = 0
    new = end+1
    for name, ids in members.items():
        h = name[0]
        if len(ids) > 1:
            cnt["collisions"] += 1
        # Consecutive ears share an open vertex. A long group can require
        # chaining even when the first and last ears have disjoint interiors.
        f = nx.Graph()
        for j, i in enumerate(ids):
            land = h if j == 0 else rng.choice([x for x in range(k) if x != d[i]])
            if land in (0, k-1) and rng.randrange(2):
                t = -i-1
                g.add_edge(t, 0 if land == 0 else end)
                colors[t] = land
            else:
                t = rng.randint(first[land], last[land])
            if j == 0:
                goal[name] = t
            if land != h:
                cnt["retargeted"] += 1
            ear = [start[i], new+j, new+j+1, t]
            if len(ids) == 1 and rng.randrange(3) == 0:
                ear = [start[i], t]
            nx.add_path(g, ear)
            nx.add_path(f, ear)
            total_price += len(ear)-1
        inner = {v for v in f if v > end}
        for i in ids:
            allowed = inner | {start[i], goal[name]}
            routes[i] = nx.shortest_path(f.subgraph(allowed), start[i], goal[name])
            for j in ids:
                if i != j:
                    allowed = inner | {start[i], start[j]}
                    true[i, j] = nx.shortest_path(f.subgraph(allowed), start[i], start[j])
        new += len(ids)+1
    assert total_price < 59
    for mask, route in lifts:
        used = []
        wall = []
        def glue(link):
            assert not wall or wall[-1] == link[0]
            wall.extend(link[bool(wall):])
        def reach(i):
            if mask >> i & 1:
                return routes[i]
            return span(start[i], first[d[i]] if i % 2 else last[d[i]])
        def join(i, j, hub):
            incoming = [0] if i is None else reach(i)
            outgoing = [end] if j is None else reach(j)
            if (None not in (i, j) and mask >> i & 1 and mask >> j & 1
                    and group[i] == group[j]):
                cnt["skip_hub"] += 1
                glue(true[i, j])
                return
            if incoming[-1] < 0:
                assert j is None and hub == k-1
                cnt["virtual_right"] += 1
                glue(incoming)
            elif outgoing[-1] < 0:
                assert i is None and hub == 0
                cnt["virtual_left"] += 1
                glue(outgoing[::-1])
            else:
                assert first[hub] <= incoming[-1] <= last[hub]
                assert first[hub] <= outgoing[-1] <= last[hub]
                glue(incoming)
                glue(span(incoming[-1], outgoing[-1]))
                glue(outgoing[::-1])
        prev = None
        for left, i, j, right in route:
            join(prev, i, left)
            glue(span(start[i], start[j]))
            used.append(i // 2)
            prev = j
        join(prev, None, k-1)
        assert sorted(used) == list(range(k-1))
        assert nx.is_simple_path(g, wall)
        assert colors[wall[0]] == 0 and colors[wall[-1]] == k-1
        assert not set(wall[1:-1]).intersection(colors)
        saving = end + 1 - len(wall)
        if mask:
            assert 59 - total_price <= saving <= 59*len(d)+sum(b-a for a, b in zip(first, last))
        else:
            assert wall == list(range(end+1))


for k in range(2, 5):
    options = [[h for h in range(k) if h != s] for i in range(k-1) for s in (i, i+1)]
    for dest in product(*options):
        check(k, dest)
for k in range(5, 8):
    for _ in range(60):
        check(k, [rng.choice([h for h in range(k) if h != s])
                  for i in range(k-1) for s in (i, i+1)])
assert all(cnt[x] for x in ("collisions", "retargeted", "skip_hub", "virtual_left", "virtual_right"))
print("All alternative-hub arrays at 2 to 4 hubs and 60 seeded arrays each at 5 to 7.")
for key in sorted(cnt):
    print(key, cnt[key])
