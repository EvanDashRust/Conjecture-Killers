"""Small controls for folded_receiver_clusters. No graph-theorem imports."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

rng = Random(640041)
stats = Counter()


def power(d):
    return d > 1 and not (d & (d - 1))


def free(edges):
    """Check loops/duplicates and every simple physical cycle."""
    adj = defaultdict(list)
    for a, b in edges:
        if a == b or b in adj[a]:
            return False
        adj[a].append(b)
        adj[b].append(a)
    for a in adj:
        seen = {a}

        def visit(v):
            for w in adj[v]:
                if a == w and len(seen) >= 3 and power(len(seen)):
                    return False
                if w > a and w not in seen:
                    seen.add(w)
                    if not visit(w):
                        return False
                    seen.remove(w)
            return True

        if not visit(a):
            return False
    return True


def check_path(n, t, B, L):
    """The systems are one- and two-legged paths with an optional shared stem."""
    T = list(range(n + 1, n + t + 1))
    if rng.randrange(2):
        T[0] = rng.randrange(n + 1)
    edges = [(i, i + 1) for i in range(n)]
    systems = {}
    prices = {}
    nxt = n + t + 1

    def path(x, y, d):
        nonlocal nxt
        vs = [x] + list(range(nxt, nxt + d - 1)) + [y]
        nxt += d - 1
        return list(zip(vs, vs[1:]))

    for x in rng.sample(range(n + 1), min(9, n + 1)):
        if x in T:
            continue
        stem = rng.randrange(min(4, B))
        tip = x
        local = []
        if stem:
            tip = nxt
            nxt += 1
            local += path(x, tip, stem)
        tagged = {}
        for y in rng.sample(T, 1 + rng.randrange(2)):
            length = rng.randint(1, B - stem)
            local += path(tip, y, length)
            tagged[y] = stem + length
        if free(edges + local):
            edges += local
            systems[x] = local
            prices[x] = tagged

    def fold(e):
        return [tuple(-1 if v in T else v for v in pair) for pair in e]

    stats["physical graphs"] += 1
    retained = {x for x in systems if all(abs(x - y) > L for y in T if y <= n)}
    hist = set()
    for x in set(retained):
        if not free(fold(systems[x])):
            assert len(prices[x]) == 2
            later = [e for e in systems[x]]
            adj = defaultdict(list)
            for a, b in later:
                adj[a].append(b)
                adj[b].append(a)
            y, z = tuple(prices[x])
            dist = {y: 0}
            todo = [y]
            for v in todo:
                for w in adj[v]:
                    if w not in dist:
                        todo.append(w)
                        dist[w] = dist[v] + 1
            k = (dist[z], min(y, z), max(y, z))
            assert power(dist[z]) and k not in hist
            hist.add(k)
            stats["internal failures"] += 1
            retained.remove(x)

    records = defaultdict(list)
    for x, z in combinations(sorted(retained), 2):
        if z - x > L:
            continue
        for y, a in prices[x].items():
            for w, b in prices[z].items():
                s = a + b + z - x
                if power(s):
                    assert y != w and s <= 2 * B + L
                    records[s].append((x, z, frozenset({y, w})))
    omit = set()
    for s, group in records.items():
        chosen = []
        labels = set()
        for x, z, pair in sorted(group, key=lambda rec: rec[1]):
            stats["cross-system failures"] += 1
            if chosen and x <= chosen[-1][1]:
                continue
            assert pair not in labels
            labels.add(pair)
            chosen.append((x, z))
            omit.update(r for r in retained if x - s <= r <= z + s)
        assert all(x in omit and z in omit for x, z, _ in group)
    retained -= omit
    for x, z in combinations(sorted(retained), 2):
        if z - x <= L:
            inside = [(i, i + 1) for i in range(x, z)]
            assert all(not x <= y <= z for y in T)
            for r in retained:
                if x <= r <= z:
                    inside.extend(systems[r])
            assert free(fold(inside))
            stats["joint folds retested"] += 1


def check_menus():
    menus = []
    for mask in range(1, 1 << 10):
        m = [i + 1 for i in range(10) if mask & (1 << i)]
        gap = max((b - a for a, b in zip(m, m[1:])), default=0)
        w = max(b - a for a in m for b in m
                if a <= b and all(x in m for x in range(a, b + 1)))
        menus.append((m, gap, w))
    for _ in range(50000):
        (a, h, w), (b, k, v) = rng.choices(menus, k=2)
        s = rng.randrange(1, 28)
        if h > v or k > w or any(power(x + y + s) for x in a for y in b):
            continue
        stats["broad-menu pair tests"] += 1
        assert w + v <= a[0] + b[0] + s


for _ in range(2000):
    check_path(rng.randrange(8, 44), rng.randint(2, 5),
               rng.randint(2, 12), rng.randint(1, 15))
check_menus()
for key in sorted(stats):
    print(key, stats[key])
