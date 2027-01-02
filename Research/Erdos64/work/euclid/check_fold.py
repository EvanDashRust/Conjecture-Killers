"""Direct quotient v. path rules, 6-contact geometry, selector and core checks."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, chain
from random import Random
import argparse
import json
from pathlib import Path

from fold import Test, bits, components, cycle, edge, edges, graph, powcycle


def dist(g, start, end):
    # No attempt to use Q to upper bound these distances.
    seen = fringe = 1 << start
    d = 0
    while fringe:
        if fringe >> end & 1:
            return d
        nxt = 0
        for i in bits(fringe):
            nxt |= g[i]
        fringe = nxt & ~seen
        seen |= fringe
        d += 1
    return None


def ispath(g, p):
    return len(p) == len(set(p)) and all(g[i] >> j & 1 for i, j in zip(p, p[1:]))


def exhaust(test, counts, sat=False, cores=False):
    found = False
    smallest = len(test.parts) + 1
    for target in range(1, 1 << len(test.parts)):
        lab = list(bits(test.labels(target)))
        if len(lab) < 6:
            continue
        active = test.active_rules(target)
        tipcount = sum(r.kind == "conflict" for r in active)
        ok = False
        for n in range(3, len(lab) - 2):
            for other in combinations(lab[1:], n - 1):
                color = {x: int(x == lab[0] or x in other) for x in lab}
                rules_ok = all(not r.fails(color) for r in active)
                g = test.quotient(target, color)
                legal = g is not None and cycle(g) is None
                assert rules_ok == legal
                counts["colorings_mod_swap"] += 1
                counts["duplicate_foot"] += g is None
                if g:
                    assert min(g[0].bit_count(), g[1].bit_count()) >= 3
                    counts["acyclic_at_dyadic_lengths"] += legal
                ok |= legal
        assert not ok or tipcount <= 1
        key = "two_plus" if tipcount >= 2 else str(tipcount)
        counts[key + ("_sat" if ok else "_unsat")] += 1
        if sat:
            assert bool(test.solve(target)) == ok
            counts["fixed_CNF"] += 1
        if cores and not ok:
            core = test.minimal_core(target)
            assert core
            counts["cores"] += 1
        found |= ok
        if ok:
            smallest = min(smallest, target.bit_count())
    if sat:
        assert bool(test.solve()) == found
        assert bool(test.solve(maximum=6)) == found
        counts["selector_pairs"] += 1
    if all(m.bit_count() >= 2 for m in test.contacts):
        assert not found or smallest <= 5
        if sat:
            assert bool(test.solve(maximum=5)) == found
    counts["tests"] += 1
    counts["admits_any"] += found


def adjoin_ears(contacts, prices):
    n = max(max(z) for z in contacts) + 1
    k = n
    es = []
    for (x, y), p in zip(contacts, prices):
        path = [x, *range(n, n + p - 1), y]
        es.extend(zip(path, path[1:]))
        n += p - 1
    return Test(graph(n, es), k)


def controls():
    counts = Counter()
    # 6 labels, 3 incompatible length-two passages.
    data = json.loads(Path(__file__).with_name("two_tips.json").read_text())
    t = Test(graph(data["vertices"], data["edges"]), data["labels"])
    exhaust(t, counts, True, True)
    core = t.minimal_core(7)
    assert len(core) == 3
    print("two-tip core", json.dumps(core, separators=(",", ":")))
    # Tight non-singleton five-child example. The length-three star has
    # no ordinary cycle. Three and three allow every balanced coloring.
    t = adjoin_ears([(0, y) for y in range(1, 6)], [3] * 5)
    assert t.solve() and not t.solve(maximum=4)
    exhaust(t, counts, True, True)
    # A path through a shared interior must never be paired with itself
    # or any other path using the same ordinary center.
    for k in range(6, 10):
        es = [(x, x + k) for x in range(k)] + [(x + k, 2*k) for x in range(k)]
        t = Test(graph(2*k + 1, es), k)
        assert all(r.kind == "power" for r in t.rules)
        exhaust(t, counts, True, True)
    # Old contacts, repeated endpoint labels, paths with common subsegments.
    rng = Random(8254)
    for j in range(155):
        k = rng.randrange(6, 10)
        size = rng.randrange(1, 5)
        chunks = [rng.sample(range(k), rng.randrange(2, min(5, k)+1))
                  for _ in range(size)]
        chunks[0] = list(set(chunks[0]) | (set(range(k)) - set(chain(*chunks))))
        n = k
        es = []
        for part in chunks:
            hub = n
            n += 1
            for x in sorted(part):
                extra = rng.randrange(4)
                path = [x, *range(n, n+extra), hub]
                es.extend(zip(path, path[1:]))
                n += extra
        g = graph(n, es)
        if not cycle(g):
            exhaust(Test(g, k), counts, True, True)
    # More than six children, distinct repeated labels on a chain of components.
    t = adjoin_ears([(x, x+1) for x in range(7)], [3, 5, 4, 2, 3, 6, 3])
    exhaust(t, counts, True, True)
    print("independent checks", json.dumps(counts, sort_keys=True))


def geometries(n):
    labels = [(), *((i,) for i in range(6)), *((i, i+1) for i in range(5))]
    for marks in combinations_with_replacement(labels, n):
        if len(set(chain(*marks))) < 6:
            continue
        if any(marks.count(m) > 1 for m in marks if len(m) == 2):
            continue  # C4
        host = list(graph(6+n, [(i, i+1) for i in range(5)] +
                          [(i+6, x) for i, m in enumerate(marks) for x in m]))
        cand = [(i+6, j+6) for i, j in combinations(range(n), 2)]
        # Hereditary pruning. A later edge cannot remove a shortcut or a cycle.
        def extend(start):
            yield tuple(host)
            for z in range(start, len(cand)):
                i, j = cand[z]
                edge(host, i, j)
                if dist(host, 0, 5) == 5 and cycle(host) is None:
                    yield from extend(z+1)
                host[i] ^= 1 << j
                host[j] ^= 1 << i
        yield from extend(0)


def census(limit):
    for n in range(3, limit+1):
        counts = Counter()
        for host in geometries(n):
            counts["rooted_arrays"] += 1
            parts = components(host, ((1 << n) - 1) << 6)
            if any(sum(bool(host[x] & part) for x in range(6)) < 2 for part in parts):
                continue
            t = Test(host, 6, validate=False)
            counts["open_low_" + str(sum(m.bit_count() < 3 for m in host[6:]))] += 1
            exhaust(t, counts, counts["tests"] % 73 == 0)
        print("off-route", n, json.dumps(counts, sort_keys=True), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--limit", type=int, default=6)
    args = p.parse_args()
    controls()
    census(args.limit)
