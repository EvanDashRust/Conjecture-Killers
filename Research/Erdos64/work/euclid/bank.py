"""Exact loss-aware absorption for a complete physical Q and one exterior bank.

Input JSON has ordinary integer vertex IDs. Q and each bank path run s -> t.
Receiver edges exclude exterior edges. Lists of prices alone are not accepted.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

from fold import Test, bits, cycle, graph, powcycle, edges


def dyad_ge(n):
    return 1 << max(2, (n-1).bit_length())


def simple(g, p):
    return len(p) == len(set(p)) and all(g[u] >> v & 1 for u, v in zip(p, p[1:]))


def check(data, require_avoidance=True):
    n = data["vertices"]
    q = data["Q"]
    d = len(q) - 1
    bank = data["bank"]
    rec = graph(n, data["receiver"])
    assert d >= 2 and simple(rec, q)
    rsites = set(q) | {i for i in range(n) if rec[i]}
    outside_edges = set()
    for p in bank:
        assert p[0] == q[0] and p[-1] == q[-1]
        assert not rsites.intersection(p[1:-1])
        assert len(set(p)) == len(p)
        for u, v in zip(p, p[1:]):
            outside_edges.add(tuple(sorted((u, v))))
    h = graph(n, edges(rec) + sorted(outside_edges))
    lengths = {len(p) - 1 for p in bank}
    l, u = min(lengths), max(lengths)
    assert lengths == set(range(l, u+1))
    if require_avoidance:
        assert cycle(h) is None
    order = q + sorted(rsites.difference(q))
    pos = {v: i for i, v in enumerate(order)}
    normalized = graph(len(order), [(pos[x], pos[y]) for x, y in edges(rec)])
    k = d+1
    test = Test(normalized, k, validate=require_avoidance)
    # The absence of a shortcut excursion and of chords certifies Q shortest.
    for i, x in enumerate(q):
        for j in range(i+2, k):
            assert not rec[x] >> q[j] & 1
    records = []
    for p in test.paths:
        i, j = p.pair
        path = tuple(order[z] for z in p.path)
        assert p.price >= j-i
        records.append((i, j, path, p.price-j+i))
    tips = {}
    for i, j, path, delta in records:
        if len(path) == 3:
            assert j == i+1 and i not in tips
            tips[i] = path[1]
    assert len(tips) == len(set(tips.values()))
    assert all(not rec[x] >> y & 1 for x, y in combinations(tips.values(), 2))
    tq = len(tips)
    w = u-l
    b = dyad_ge(d+l)-d-u-1
    if require_avoidance:
        assert tq <= b < d-(u-2*l)
    counts = Counter()
    forbidden = []
    # Loss of a replaced edge and loss of its tip count together once.
    loss, intervals, interiors = [], [], []
    for x, (i, j, path, delta) in enumerate(records):
        a = set(path[1:-1])
        intervals.append(set(range(i,j+1)))
        interiors.append(a)
        lost = {r for r, t in tips.items() if i <= r < j or t in a}
        loss.append(lost)
        for r, t in tips.items():
            if t in a:
                assert i-(delta+2)//2 <= r < j+(delta+2)//2
        p = len(path)-1
        if powcycle(p):
            counts["powered"] += 1
            avail = [r for r, t in tips.items() if i <= r < j and t not in a]
            if require_avoidance:
                assert delta > len(avail)
                assert delta != 1 or i + p//2 - 1 not in tips
    # Each compatible subset is a simultaneous substitution. Different
    # orderings reaching the same subset have identical losses and gains.
    compatible = [set() for _ in records]
    for x, y in combinations(range(len(records)), 2):
        if interiors[x].isdisjoint(interiors[y]):
            a, b0, p, _ = records[x]
            c, d0, r, _ = records[y]
            if intervals[x].isdisjoint(intervals[y]):
                compatible[x].add(y)
                compatible[y].add(x)
            if powcycle(len(p)+len(r)-2):
                counts["power_sum_pairs"] += 1
                # Close by either pairing of the two pairs' ends.
                for left, right in [(c, d0), (d0, c)]:
                    lo, hi = sorted((a, left))
                    lo2, hi2 = sorted((b0, right))
                    if not (hi < lo2 or hi2 < lo):
                        continue
                    p1 = set(range(lo, hi))
                    p2 = set(range(lo2, hi2))
                    free = [z for z in p1 | p2 if z in tips
                            and tips[z] not in interiors[x] | interiors[y]]
                    price = len(p)+len(r)-2+len(p1)+len(p2)
                    if require_avoidance:
                        assert dyad_ge(price) > price+len(free)
                    counts["connector_tests"] += 1
    reached = {frozenset()}
    todo = [frozenset()]
    while todo:
        chosen = todo.pop()
        lost = set().union(*(loss[x] for x in chosen))
        total = sum(records[x][-1] for x in chosen)
        if total-len(lost) > b-tq:
            forbidden.append(sorted(chosen))
        if require_avoidance:
            assert total-len(lost) <= b-tq
        # Independently restore every surviving triangle, in each combination,
        # and check the actual simple route and each given exterior closure.
        remains = sorted(set(tips)-lost)
        starts = {records[x][0]: x for x in chosen}
        for mask in range(1 << len(remains)):
            active = {remains[i] for i in bits(mask)}
            path = [q[0]]
            i = 0
            while i < d:
                if i in starts:
                    _, j, p, _ = records[starts[i]]
                    path.extend(p[1:])
                    i = j
                else:
                    if i in active:
                        path.append(tips[i])
                    i += 1
                    path.append(q[i])
            assert len(path)-1 == d+total+len(active) and simple(rec, path)
            for ext in bank:
                cir = path+ext[-2:0:-1]
                assert simple(h, cir) and h[cir[-1]] >> cir[0] & 1
                if require_avoidance:
                    assert not powcycle(len(cir))
                counts["verified_closures"] += 1
        for x in range(len(records)):
            if x in chosen or not chosen <= compatible[x]:
                continue
            if records[x][-1] > w+tq-len(lost)+1:
                counts["over_width"] += 1
                continue
            counts["prefix_steps"] += 1
            nxt = chosen | {x}
            if nxt not in reached:
                reached.add(nxt)
                todo.append(nxt)
    counts["prefix_sets"] = len(reached)
    return dict(d=d, l=l, u=u, W=w, E=u-2*l, T=tq, B=b,
                violations=forbidden, paths=len(records),
                low_open=[v for v in sorted(rsites.difference(q)) if rec[v].bit_count()<3],
                no_adjacent_high=all(min(h[i].bit_count(), h[j].bit_count()) <= 3
                                     for i, j in edges(h)), counts=dict(counts))


if __name__ == "__main__":
    result = check(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps(result, sort_keys=True))
