"""Finite geometric checks for the one-arm extension; no asymptotic claim."""

from collections import defaultdict
from itertools import combinations
from random import Random

rng = Random(634931)


def aggregate_pruning():
    # Every occurrence can reach every other source bin of its owner.
    bins = rng.randrange(4, 39)
    count = rng.randrange(1, 65)
    occ = {i: sorted(rng.sample(range(bins), rng.randrange(1, bins + 1)))
           for i in range(count)}
    first = [None] * bins
    for i, occupied in occ.items():
        for left, right in combinations(occupied, 2):
            for inside in range(left + 1, right):
                choice = (right, left, i)
                if first[inside] is None or choice < first[inside]:
                    first[inside] = choice
    retained = 0
    for i, occupied in occ.items():
        good = []
        for j in occupied:
            edge = first[j]
            if edge and (i == edge[2] or occupied[-1] > edge[0]):
                continue
            good.append(j)
        assert len(good) <= 3
        retained += len(good)
    return sum(map(len, occ.values())), retained


def hinge():
    # Actual rail positions from -a to 0, and from 0 to b. The left
    # portion is paid by one chain. The right portion has no rail edge.
    # Edges off the axis are individually no shorter than their gaps.
    a, b = rng.randrange(0, 14), rng.randrange(14, 32)
    tips = sorted(set([-a, 0, b] + [rng.randint(-a, 0) for _ in range(3)]))
    ends = {t: [] for t in tips}
    for u, v in combinations(tips, 2):
        if rng.random() < .48 or (u == 0 and v == b):
            length = v-u + rng.randrange(0, 18)
            ends[u].append((v, length, False))
            ends[v].append((u, length, False))
    extra = 0
    for x, y in zip(tips, tips[1:]):
        if y > 0:
            continue
        add = int(rng.random() < .25)
        extra += add
        ends[x].append((y, y-x+add, True))
        ends[y].append((x, y-x+add, True))
    visits = 0
    todo = [(-a, {-a}, [])]
    while todo:
        u, seen, path = todo.pop()
        if u == b:
            if 0 not in seen:
                continue
            visits += 1
            cut = next(i for i, p in enumerate(path) if p[0] == 0)
            r = rng.randrange(2, 15)
            genuine = 0
            for half in (path[:cut][::-1], path[cut:]):
                remaining = r
                for _, cost, chain in half:
                    used = min(cost, remaining)
                    remaining -= used
                    if not chain:
                        genuine += used
            assert genuine >= r - extra
            continue
        for v, cost, chain in ends[u]:
            if v not in seen:
                todo.append((v, seen | {v}, path + [(u, cost, chain)]))
    assert visits
    return visits


def nested_cuts():
    # Confinement of reassigned dense contacts and disjoint windows.
    T = rng.randint(50, 150)
    n = 24*T
    values = [0]
    while values[-1] < n:
        values.append(values[-1] + rng.choice([1, 1, 1, 1, 0, -1]))
    first = {}
    for i, f in enumerate(values):
        first.setdefault(f, i)
    marks = [first[f] for f in range(T, n-T)]
    kept = []
    for x in marks:
        if not kept or values[x] - values[kept[-1]] > 10*T:
            kept.append(x)
    activated = 0
    occupied = set()
    for x in kept:
        assert x-T >= 0 and x+T < len(values)
        window = list(range(x-T, x+T+1))
        assert occupied.isdisjoint(window)
        occupied.update(window)
        delta = rng.choice([.3, .6, .9])
        num = int(delta*T)
        rng.shuffle(window)
        A = set(window[:num]) | {x}
        margin = int(num / 8)
        interior = {p for p in A if abs(p-x) <= T-margin}
        assert len(interior) >= num / 2
        activated += len(interior)
        small_radius = max(1, margin//2)
        assert all(abs(p-x)+small_radius <= T for p in interior)
    return len(kept), activated


if __name__ == "__main__":
    cuts = [aggregate_pruning() for _ in range(300)]
    print("Aggregate pruning incidences", sum(x for x, _ in cuts),
          "after discards", sum(y for _, y in cuts))
    print("Two-sided compulsory-visit layouts", sum(hinge() for _ in range(3000)))
    data = [nested_cuts() for _ in range(300)]
    print("Outer windows", sum(x for x, _ in data),
          "interior reassigned sites", sum(y for _, y in data))
