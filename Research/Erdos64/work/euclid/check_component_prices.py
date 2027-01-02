"""Path-price controls for a component with true outside labels.

For the folding consequence explicitly test the resulting powered-passage
condition. No small graph is called a one-defect order minimum.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from random import Random
import networkx as nx
rng = Random(649314)
cnt = Counter()


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def runs(adj, start, end, allow):
    path = [start]
    def go(v):
        for x in adj[v]:
            if x == end:
                yield tuple(path+[x])
            elif x in allow and x not in path:
                path.append(x)
                yield from go(x)
                path.pop()
    return list(go(start))


def component(adj, seed, admitted):
    stack = [seed]
    c = {seed}
    while stack:
        for x in adj[stack.pop()]:
            if x not in c and x in admitted:
                stack.append(x)
                c.add(x)
    return c


def check(base, feet):
    w = len(base)
    core = set(range(w))
    adj = [set(base[x]) for x in range(w)]
    labs = set(range(w, w+len(feet)))
    for f in feet:
        for a in f:
            adj[a].add(len(adj))
        adj.append(set(f))
    all_paths = {(x, y): runs(adj, x, y, core) for x, y in combinations(sorted(labs), 2)}
    prices = {key: {len(p)-1 for p in ps} for key, ps in all_paths.items()}
    cnt["arrays"] += 1
    def values(x, y):
        return prices[min(x, y), max(x, y)]
    for (a, b), routes in all_paths.items():
        for P in routes:
            n = len(P)-1
            used = set(P)
            outside = core-used
            ext = set()
            debit = 0
            for x in labs-{a, b}:
                at = set()
                for i in range(1, n):
                    for exit_path in runs(adj, P[i], x, outside):
                        cost = len(exit_path)-1
                        assert i+cost in values(a, x)
                        assert n-i+cost in values(b, x)
                        at.add(i)
                        cnt["exits"] += 1
                sub = {p-q for p in values(a, x) for q in values(b, x)}
                assert {2*i-n for i in at} <= sub
                ext.update(at)
                debit += len(at)
            cnt["paths"] += 1
            cnt["overlap"] += int(debit > len(ext))
            if n != max(values(a, b)):
                continue
            r = len(values(a, b))-1
            todo = outside.copy()
            possible = all(len(adj[v]) >= 2 for v in core)
            possible &= sum(len(adj[v]) == 2 for v in core) <= 1
            all_power = True
            while todo:
                z = component(adj, min(todo), todo)
                todo -= z
                labels = {x for v in z for x in adj[v] if x not in z}
                pins = [i for i in range(n+1) if P[i] in labels]
                if labels - used:
                    assert all(i in ext for i in pins if 0 < i < n)
                    cnt["paid_components"] += 1
                    continue
                assert len(pins) <= r+2
                possible &= len(pins) >= 2
                if any(len(adj[v]) == 2 for v in z):
                    continue
                powers = set()
                for i, j in combinations(pins, 2):
                    for arm in runs(adj, P[i], P[j], z):
                        cost = len(arm)-1
                        if cost == 2 or dyadic(cost):
                            powers.add((cost, j-i))
                if not powers:
                    all_power = False
                else:
                    cnt["power_arms"] += 1
            if possible and all_power:
                # Test the dyadic guard even on tiny graphs without a
                # blanket assumption about forbidden subgraphs.
                if any(dyadic(len(p)) for x in range(len(adj)) for y in adj[x]
                       if x < y for p in runs(adj, x, y, set(range(len(adj))))
                       if len(p) >= 3):
                    continue
                assert n <= (12*r*r + 1)*(r+2)+2+len(ext)
                cnt["guarded"] += 1
            elif possible:
                cnt["missing_power"] += 1
    return max(map(len, prices.values())), max(map(max, prices.values()))


# All labelled contact arrays up to permutation of equal-role labels on
# connected atlas interiors through order three, 2, 3 or 4 terminals.
for f in nx.graph_atlas_g():
    if len(f) not in (1, 2, 3) or not nx.is_connected(f):
        continue
    sets = [list(t) for i in range(1, len(f)+1) for t in combinations(sorted(f), i)]
    for k in (2, 3, 4):
        for labels in combinations_with_replacement(sets, k):
            check(f, labels)
for u in (4, 5, 6):
    for _ in range(45):
        f = nx.path_graph(u)
        for x, y in combinations(range(u), 2):
            if rng.randrange(10) == 0:
                f.add_edge(x, y)
        check(f, [rng.sample(range(u), rng.randint(1, 2)) for j in range(4)])
for size in (4, 12, 20):
    # A tree with full ordinary vertices, two labels at each endpoint.
    f = nx.path_graph(size)
    k, m = check(f, [[x] for x in f]+[[0], [size-1]])
    assert k == 1 and m == size+1
    print("tree", size, "labels", size+2, "maximum", m, "pair cardinality", k)
for key in sorted(cnt):
    print(key, cnt[key])
