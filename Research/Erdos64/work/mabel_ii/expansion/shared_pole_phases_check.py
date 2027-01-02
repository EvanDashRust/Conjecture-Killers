"""Finite checks for shared_pole_phases.md and shared_phase_volume.md."""
from collections import Counter
from itertools import combinations
from math import ceil, log, sqrt
from random import Random
import networkx as nx

counts = Counter()
rng = Random(20270102)


def route(g, s, t, blocked):
    q = [s]
    prev = {s: None}
    for v in q:
        if v == t:
            break
        for u in g[v]:
            if u not in prev and u not in blocked:
                prev[u] = v
                q.append(u)
    out = []
    while t is not None:
        out.append(t)
        t = prev[t]
    return out[::-1]


def atlas():
    for g in nx.graph_atlas_g():
        if len(g) < 4 or nx.node_connectivity(g) < 3:
            continue
        edges = list(map(frozenset, g.edges))
        for marker in edges:
            x, y = tuple(marker)
            h = g.copy()
            h.remove_edge(x, y)
            pairs = set(combinations((e for e in edges if e != marker), 2))
            for path in nx.all_simple_paths(h, x, y):
                ss = set(map(frozenset, zip(path, path[1:])))
                for a, b in combinations(ss, 2):
                    pairs.discard((a, b))
                    pairs.discard((b, a))
            for a, b in sorted(pairs, key=lambda r: tuple(map(sorted, r))):
                common = marker & a & b
                if common:
                    u, = common
                    z, = marker - common
                    for pick, sib in [(a, b), (b, a)]:
                        t, = pick - common
                        w, = sib - common
                        # Start at u, avoiding z, or start at z with u free.
                        p1 = [u] + route(g, w, t, {u, z})
                        p2 = route(g, z, w, {u, t}) + [u]
                        # At an unavailable u follow the high link free.
                        p3 = route(g, z, t, {u})
                        for p in (p1, p2, p3):
                            assert nx.is_simple_path(h, p) and p[-1] in pick
                            used = set(map(frozenset, zip(p, p[1:])))
                            assert pick not in used
                            if p is not p3:
                                assert sib in used
                            assert pick & set(p) == ({t, u} if p is p1 else {p[-1]})
                        counts["common-pole tests"] += 1
                else:
                    assert len(marker | a | b) == 6
                    f = h.copy()
                    f.remove_edges_from([tuple(a), tuple(b)])
                    shores = list(nx.connected_components(f))
                    assert len(shores) == 2
                    for left, right in (shores, shores[::-1]):
                        start, = marker & left
                        old, = marker & right
                        for pick, sib in [(a, b), (b, a)]:
                            avoid, = pick & left
                            end, = pick & right
                            u, = sib & left
                            v, = sib & right
                            p = route(f, start, u, {avoid}) + route(f, v, end, {old})
                            assert nx.is_simple_path(g, p)
                            assert set(p) & (marker | pick) == {start, end}
                            counts["independent-cut tests"] += 1
                    for e in (a, b):
                        assert sum(e in q for q in pairs) == 1


def terminal_drops():
    for _ in range(120):
        n = rng.randint(3, 8)
        base = nx.cycle_graph(n)
        for _ in range(3):
            a, b = rng.sample(range(n), 2)
            base.add_edge(a, b)
        g = base.copy()
        x = -1
        vals = []
        realized = set()
        for j in range(n + 4):
            u = rng.randrange(n)
            price = rng.randint(2, 12)
            internal = list(range(100*j+100, 100*j+99+price))
            nx.add_path(g, [x] + internal + [u])
            approaches = [len(q)-1 for q in nx.all_simple_paths(base, 0, u)]
            if u == 0:
                approaches = [0]
            vals.append((u, price, max(approaches)))
            realized.update(p+price for p in approaches)
        actual = {len(q)-1 for q in nx.all_simple_paths(g, 0, x)}
        assert actual == realized
        p = max(actual)
        assert all(delta <= p-b for _, b, delta in vals)
        counts["terminal gates"] += len(vals)
        counts["repeated gates"] += len(vals)-len({r[0] for r in vals})


def payment():
    cases = 0
    for l in [16, 28, 100, 1000, 10000, 10**5, 10**6, 10**7, 10**8]:
        w = log(2*l)
        v = log(2+w)
        c = min(ceil(sqrt(l)*w)+2, l+1)
        for _ in range(200):
            p = rng.randint(2, c)
            left = l
            spent = weight = total = 0
            cost = 0.
            events = 0
            while p >= 2 and left >= p / 2:
                events += 1
                left -= p / 2
                spent += p
                drop = rng.choice([0, 1, 2, min(p, rng.randint(1, int(w*w)+1))])
                price = 1 << (max(drop, 1)-1).bit_length()
                assert price >= drop and price <= 2*max(1, drop)
                total += price
                weight += price*events
                t = log(2+price+w)
                cost += t + sqrt(price*t)
                p -= max(1, drop)
            assert events <= 3*sqrt(l) and spent <= 2*l
            assert total <= 4*c and weight <= 8*l
            assert cost <= 24*sqrt(l)*v
            assert w*(w+sqrt(c*w)) <= 20*sqrt(l)*v
            cases += 1
    counts["weighted drop lists"] = cases


if __name__ == "__main__":
    atlas()
    terminal_drops()
    payment()
    assert all(counts[s] for s in ("common-pole tests", "independent-cut tests", "repeated gates"))
    for s in sorted(counts):
        print(s, counts[s])
