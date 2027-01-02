"""Local controls for radial_terminal_paths.md.  Run python -B."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

import networkx as nx

rng = Random(202701021027)


def add_path(graph, start, end, prefix, length):
    p = [start] + [(prefix, j) for j in range(1, length)] + [end]
    nx.add_path(graph, p)
    return p


def example(s, t):
    # The old block has genuine subdivided edges, each with its own shortcut
    # off that block.  Congruence and the topology are the fixtures here.
    anchors = list(range(4))
    pairs = list(combinations(anchors, 2))
    stars = nx.Graph()
    old = {}
    true = {}
    leaves = {}
    for j, (x, y) in enumerate(pairs):
        p = add_path(stars, x, y, ("old", j), 3 * s)
        old[j] = p
        other = add_path(stars, p[1], p[1 + 2 * s], ("new", j), s)
        true[j] = p[:1] + other + p[2 + 2 * s:]
        assert len(true[j]) == 2 * s + 1
        for a in (1, s + 1):
            leaf = ("leaf", j, a)
            z = rng.randrange(2, t + 1)
            leaves[j, a] = add_path(stars, true[j][a], leaf, ("leg", j, a), z)
    # Each minimum path is computed independently. They are jointly admissible.
    assigned = set()
    charges = 0
    uses = 0
    reserved = {}
    for j, (x, y) in enumerate(pairs):
        banned = set(anchors) - {x, y}
        paths = list(nx.all_simple_paths(stars.subgraph(set(stars) - banned), x, y))
        assert sorted(len(p)-1 for p in paths) == [2 * s, 3 * s]
        c = min(paths, key=len)
        assert c == true[j]
        far = stars.subgraph(set(stars) - set(c))
        seen = set()
        local = {x, y}
        local.update(c)
        for i, v in enumerate(c):
            if i % s == 0:
                continue
            for w in stars[v]:
                if w in c:
                    continue
                comp = nx.node_connected_component(far, w)
                assert not comp.intersection(anchors)
                if w in seen:
                    continue
                seen.update(comp)
                local.update(comp)
                access = nx.single_source_shortest_path_length(far, w, cutoff=t - 1)
                for u in access:
                    assert u not in reserved or reserved[u] == j
                    reserved[u] = j
                if len(access) < len(comp):
                    charges += 1
        own = local - {x, y}
        assert assigned.isdisjoint(own)
        assigned.update(own)
        f = stars.subgraph(local)
        assert nx.shortest_path_length(f, x, y) == len(c)-1
        for path in nx.all_simple_paths(f, x, y):
            assert (len(path)-1) % s == 0
            assert len(path) >= len(c)
            uses += 1
    # A string uses the old representatives in either orientation.
    for x, y, z in ((0, 1, 2), (0, 3, 1), (2, 1, 0)):
        a, b = pairs.index(tuple(sorted((x, y)))), pairs.index(tuple(sorted((y, z))))
        first = true[a] if x < y else true[a][::-1]
        second = true[b] if y < z else true[b][::-1]
        whole = first[:-1] + second
        assert len(whole) == len(set(whole))
        assert len(whole) - 1 == 4 * s
        leg = leaves[b, 1]
        rooted = whole[:whole.index(leg[0])] + leg
        assert len(rooted) == len(set(rooted)) and rooted[0] == x and z not in rooted
        uses += 1
    return charges, uses


def signs():
    count = 0
    for s in range(3, 80):
        if not s & (s - 1):
            continue
        for w, b in product([1 << i for i in range(8)], range(s)):
            for lost in product((-1, 1), repeat=2):
                available = {(w * 2 + b * (i+j)) % s
                             for i, j in product((-1, 1), repeat=2)
                             if (i, j) != lost}
                assert w * 2 % s in available
                assert any((x-y-2*b) % s == 0 for x, y in product(available, repeat=2))
                assert (1 << 20) % gcd(2*w, s) == 0
                count += 1
    return count


def budgets():
    count = 0
    for j in range(1, 250):
        xi = F(j, 1000)
        r = F(1, 2) - xi/2
        d = 1 - xi
        H = xi/100
        M0, M1 = 1-7*xi/8, 1-3*xi/4
        K7 = 1-xi/8-14*xi/100
        assert 2*r == d
        assert d+H < M0 < M1 < K7 < 1
        assert H < r < d < 1
        for delta in (2*xi, F(1, 4), (1 + xi) / 2):
            if delta > xi:
                assert 1 + d / (1-delta) > 2
        count += 1
    return count


if __name__ == "__main__":
    tests = [example(s, t) for s in range(3, 16) for t in (3, 6, 9, 12)]
    print("PASS  joint shortest transits, private reached sets, rooted paths")
    print("fixtures=%d  truncated-components=%d  through-and-rooted=%d" %
          (len(tests), sum(t[0] for t in tests), sum(t[1] for t in tests)))
    print("PASS  signed visits=%d  rational power regimes=%d" % (signs(), budgets()))
