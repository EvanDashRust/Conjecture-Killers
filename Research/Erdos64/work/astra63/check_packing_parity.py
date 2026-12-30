"""Finite arithmetic, two-end and translated-prefix tests of packing_parity.md."""
from math import log
from random import Random


rng = Random(64914)


def paths(graph, s, blocked=frozenset()):
    todo = [(s,)]
    while todo:
        p = todo.pop()
        yield p
        todo.extend(p+(x,) for x in graph[p[-1]]-set(p)-blocked)


def two_directions():
    cases = stars = routes = listed = cuts = 0
    for _ in range(850):
        n = rng.randint(5, 14)
        u, v = n, n+1
        r = {i: set() for i in range(n+2)}

        def add(a, b):
            r[a].add(b)
            r[b].add(a)

        add(u, v)
        for i in range(n):
            add(i, (i+1) % n)
            add(i, u)
            add(i, v)
            if rng.randrange(11) == 0:
                add(i, (i+2) % n)
        y = {i: r[i]-{u, v} for i in range(n)}
        hi = rng.randrange(n)
        subdiv = {hi, (hi+1) % n}
        z = {u, v} | subdiv
        f = {i: set(ns) for i, ns in r.items()}
        starts = rng.sample(range(n), 2)
        sets = []
        for anchor in (v, u):
            active = {i for i in range(n) if rng.randrange(8) == 0}
            sets.append(active)
            for i in active:
                f[anchor].remove(i)
                f[i].remove(anchor)
        for a, b in ((u, v), tuple(subdiv)):
            f[a].remove(b)
            f[b].remove(a)
        s, t = starts
        p = max((w for w in paths(y, s) if w[-1] == t), key=len)
        m = len(p)-1
        lists = []
        for k, start in enumerate(starts):
            init = 3 if start in sets[1-k] else 1
            costs = set()
            short = set()
            for w in paths(y, start):
                if w[-1] not in sets[k]:
                    continue
                routes += 1
                a = len(w)-1
                real = a+int(any({i, j} == subdiv for i, j in zip(w, w[1:])))
                costs.add(init+real)
                if a <= m:
                    short.add(a)
            assert short <= {x-init-d for x in costs for d in (0, 1)}
            assert len(short) <= 2*len(costs)
            lists.append(short)
            listed += len(short)
        for rad in range(1, 5):
            good = {x for i, x in enumerate(p)
                    if i >= rad and m-i >= rad
                    and lists[0].isdisjoint(range(i, i+rad+1))
                    and lists[1].isdisjoint(range(m-i, m-i+rad+1))}
            bad = set(p)-good
            assert len(bad) <= 2*rad + (rad+1)*sum(map(len, lists))
            reach = set(p)
            front = good
            for layer in range(1, rad+1):
                before = reach | z
                front = {w for x in front for w in y[x]}-reach
                cuts += len(front)
                assert front.isdisjoint(sets[0] | sets[1])
                reach |= front
                now = reach | z
                marks = z | bad | (now-before)
                for x in now-marks:
                    assert r[x] == f[x] and r[x] <= now
                    stars += 1
                cases += 1
    assert cuts > 0 and stars > 0
    print("terminal routes", routes, "truncated list entries", listed)
    print("layers", cases, "new sites", cuts, "full stars", stars)


def across_steps():
    outside = nimages = noptions = 0
    for _ in range(1800):
        pos = rng.randrange(12)
        y = set()
        translations = set()
        lengths = set()
        charged = 0
        for _ in range(rng.randint(2, 25)):
            m = rng.randrange(1, 25)
            subset = rng.sample(range(m+1), rng.randrange(m+2))
            charged += len(subset)
            for x in subset:
                b = rng.randrange(2, 22)
                # Shift positions by a true slot attaining both parities
                # on at least 1/8 of its maximum.
                slot = set(range((b+1)//2, b+1))
                if b == 3:
                    slot.add(1)
                assert all(8*sum(a % 2 == r for a in slot) >= b for r in (0, 1))
                start = pos+x
                y.add(start)
                translations.update(range(start, start+b+1))
                lengths.update(start+a for a in slot)
            pos += m+rng.randrange(3)
        assert charged <= 2*len(y)
        assert y <= translations
        for r in (0, 1):
            assert len(translations) <= 48*sum(x % 2 == r for x in lengths)
        outside += len(y)
        nimages += charged
        noptions += len(lengths)
    print("lifted prefix images", nimages, "outside costs", outside,
          "root prices", noptions)


def aggregation():
    def f(t):
        return 1/log(2+t)

    for _ in range(7500):
        pairs = [(rng.randint(1, 1000), rng.randint(0, 100000))
                 for _ in range(rng.randint(1, 20))]
        total = sum(m for m, _ in pairs)
        a = sum(s for _, s in pairs)
        d = max(s for _, s in pairs)
        cost = sum(m*f(s/m) for m, s in pairs)
        assert cost + 1e-8 >= total*f(min(a/total, d))
    for order in range(5, 10000):
        assert (3*order-2)/2-4 > order-3
    print("weighted inequalities", 7500, "open-cycle size checks", 9995)


if __name__ == "__main__":
    two_directions()
    across_steps()
    aggregation()
