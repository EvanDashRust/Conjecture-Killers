"""Physical checks of a terminal turn and the uniform opposite-box rule."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng = Random(649300)
count = Counter()


def choices(k, dest):
    d = [i for j in range(k-1) for i in (j, j+1)]
    for mask in range(1, 1 << len(d)):
        ends = [[] for _ in range(k)]
        for i, h in enumerate(d):
            ends[dest[i] if mask >> i & 1 else h].append(i)
        if any(len(b) != 2-(j in (0, k-1)) for j, b in enumerate(ends)):
            continue
        trail = []
        left = 0
        while left != k-1:
            i = ends[left].pop()
            j = i ^ 1
            right = dest[j] if mask >> j & 1 else d[j]
            ends[right].remove(j)
            trail.append((i, j))
            left = right
        if len(trail) == k-1:
            yield mask, trail


def span(a, b):
    f = 1 if b >= a else -1
    return list(range(a, b+f, f))


def link(u, v, serial):
    # Three independent unit substitutions in a private two-contact body.
    root = 10000+serial*100
    labels = [root+4*j for j in range(6)]
    ans = []
    for changes in product((0, 1), repeat=3):
        w = [u, labels[0]]
        for j, change in enumerate(changes):
            w.append(labels[j]+1)
            if change:
                w.append(labels[j]+2)
            w.append(labels[j+1])
        w.append(v)
        ans.append((sum(changes), w))
    return ans


def trial(k, dest, mask, order):
    old = [128*i for i in range(k)]
    n = old[-1]
    g = nx.path_graph(n+1)
    starts = [128*j+v for j in range(k-1) for v in (36, 92)]
    d = [i for j in range(k-1) for i in (j, j+1)]
    def route(i):
        if mask >> i & 1:
            return [starts[i], n+1+i, old[dest[i]]]
        return span(starts[i], old[d[i]])
    wall = [0]
    for i in range(len(d)):
        nx.add_path(g, route(i))
    for i, j in order:
        assert route(i)[-1] == wall[-1]
        wall.extend(route(i)[::-1][1:])
        wall.extend(span(starts[i], starts[j])[1:])
        wall.extend(route(j)[1:])
    assert wall[-1] == n and nx.is_simple_path(g, wall)
    idx = {x: j for j, x in enumerate(wall)}
    moved = [i for i in range(len(d)) if mask >> i & 1]
    pivot = rng.choice(moved)
    x = starts[pivot]
    # Mate locations are chosen before distinguishing kept and omitted arcs.
    possible = [128*i+off for i in range(k-1) for off in (18, 64, 110)
                if abs(128*i+off-x) > 60]
    pairs = {}
    for y in possible:
        states = {j in idx for j in range(y-8, y+9)}
        assert len(states) == 1
        pairs[states.pop()] = y
    for kept, y in pairs.items():
        # Reserve rungs on both sides, with distinct tips and pairwise
        # disjoint open supports even though the unused half is present.
        local = g.copy()
        rungs = {}
        for j, off in enumerate([-8, -6, -4, -2, 2, 4, 6, 8]):
            u, v = x+off, y-off
            rungs[off] = link(u, v, j)
            for _, path in rungs[off]:
                nx.add_path(local, path)
            body = set().union(*(set(p[1:-1]) for _, p in rungs[off]))
            assert set().union(*(set(local[z]) for z in body))-body == {u, v}
        # Force one unavailable rung, then skip it.
        forbidden = rng.choice(list(rungs))
        good = [off for off in rungs if off != forbidden and ((x+off in idx) != kept)]
        assert len(good) >= 3
        i, j = good[0], good[-1]
        if kept:
            a, b, c, e = y-i, x+i, x+j, y-j
        else:
            a, b, c, e = x+i, y-i, y-j, x+j
        assert a in idx and e in idx and set(span(b, c)).isdisjoint(wall)
        def oriented(z, begin):
            return z if z[0] == begin else z[::-1]
        totals = set()
        base = None
        for weight, path in rungs[i]:
            switch = oriented(path, a)+span(b, c)[1:]+oriented(rungs[j][0][1], c)[1:]
            if idx[a] < idx[e]:
                lifted = wall[:idx[a]]+switch+wall[idx[e]+1:]
            else:
                lifted = wall[:idx[e]]+switch[::-1]+wall[idx[a]+1:]
            assert lifted[0] == 0 and lifted[-1] == n
            assert nx.is_simple_path(local, lifted)
            if base is None:
                base = len(lifted)-1
            assert len(lifted)-1 == base+weight
            totals.add(len(lifted)-1)
            count["variations"] += 1
        assert len(totals) == 4
        count["reversed"] += int(idx[a] > idx[e])
        count["retained" if kept else "absent"] += 1
    count["initial_paths"] += 1


for k in (2, 3, 4, 5, 6):
    dom = [[h for h in range(k) if h != a] for i in range(k-1) for a in (i, i+1)]
    for order in range(30):
        dest = [rng.choice(d) for d in dom]
        for mask, trail in choices(k, dest):
            trial(k, dest, mask, trail)

# If the opposite box straddles a changed endpoint, detouring as if it
# were absent need not be simple. This is a deliberate invalid input.
f = nx.path_graph(101)
f.add_edges_from([(0, 20), (18, 70), (22, 60)])
base = [0]+list(range(20, 101))
wrong = [0]+list(range(20, 61))+list(range(22, 17, -1))+list(range(70, 101))
assert nx.is_path(f, wrong) and not nx.is_simple_path(f, wrong)
assert set(z for z in wrong if wrong.count(z) > 1) == {20, 21, 22}
print("partially used mate control", [20, 21, 22])
for k in sorted(count):
    print(k, count[k])
assert count["retained"] and count["absent"] and count["reversed"]
