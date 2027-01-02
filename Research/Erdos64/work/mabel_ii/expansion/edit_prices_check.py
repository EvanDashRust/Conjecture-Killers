"""Integer and physical interfaces for edit_prices.md, with fixed seeds."""
from collections import Counter
from math import gcd
from random import Random
from itertools import pairwise
import networkx as nx

counts = Counter()
rng = Random(640037)


def survival():
    for rep in range(400):
        m = 300
        base = list(range(m))
        edge = lambda a, b: tuple(sorted((a, b)))
        old = {edge(x, y) for x, y in pairwise(base + [0])}
        windows, choices = [], []
        a = 0
        while a < m - 16:
            l = rng.randint(5, 15)
            windows.append(list(range(a, a + l + 1)))
            choices.append([[a, a + l], [a, a + 1, a + l],
                            [a, m + a, m + a + 1, a + l], windows[-1]])
            a += l + rng.randint(0, 1)
        # A final simple cycle with omissions, reversals and new occupied sites.
        path = list(base)
        for _ in range(4):
            x = rng.randrange(0, len(path) - 18)
            y = x + rng.randint(2, 17)
            if rng.randrange(2):
                path[x:y] = reversed(path[x:y])
            else:
                del path[x:y]
        for _ in range(4):
            v = rng.choice(choices)[2][1]
            if v not in path:
                path.insert(rng.randrange(len(path)), v)
        new = {edge(x, y) for x, y in pairwise(path + path[:1])}
        b = len(new - old)
        assert len(old - new) == m - len(path) + b
        total = partial = lost = 0
        options = {}
        for w, menu in zip(windows, choices):
            edges = {edge(i, j) for i, j in pairwise(w)}
            if not (edges & new):
                continue
            if not edges <= new:
                partial += 1
                continue
            if set(menu[2][1:-1]) & set(path):
                lost += 1
                continue
            i = path.index(w[0])
            if path[(i + 1) % len(path)] != w[1]:
                i = path.index(w[-1])
                menu = [s[::-1] for s in menu]
                w = w[::-1]
            assert (path * 2)[i:i + len(w)] == w
            assert i not in options
            options[i] = (len(w) - 1, rng.choice(menu))
            total += len(w) - 1
        assert partial <= 2*b and lost <= b
        assert total >= sum(len(w)-1 for w in windows) - len(old-new) - 3*b*15
        counts['reversals or occupied sites'] += lost + partial
        if not options:
            continue
        # Apply simultaneous substitutions even across the end of the list.
        pos = start = next(iter(options))
        result = []
        savings = 0
        while pos < start + len(path):
            spec = options.get(pos % len(path))
            if spec:
                oldlen, sub = spec
                assert sub[0] == path[pos % len(path)]
                assert sub[-1] == path[(pos + oldlen) % len(path)]
                result += sub[:-1]
                savings += oldlen - len(sub) + 1
                pos += oldlen
            else:
                result.append(path[pos % len(path)])
                pos += 1
        assert pos == start + len(path)
        assert len(result) == len(set(result)) == len(path) - savings
        counts['simultaneous simple cycles'] += 1


def uneven():
    for _ in range(100):
        menus = []
        for _ in range(320):
            h = rng.randint(1, 13)
            x = rng.randrange(h)
            A = {0, h, x, x+1, rng.randint(0, h)}
            assert gcd(*A) == 1
            menus.append(A)
        W = sum(max(A) for A in menus)
        K = sum(len(A)-1 for A in menus)
        H = max(map(max, menus))
        r = (12*H*W + K-1)//K
        ways = 1
        for A in menus:
            z = 0
            for a in A:
                z |= ways << a
            ways = z
        length = W - 2*r + 1
        assert length > 0
        assert ((ways >> r) & ((1 << length) - 1)).bit_count() == length
        counts['interior savings'] += length


def ears():
    for trial in range(120):
        G = nx.path_graph(24)
        # Several ears can have the very same earlier auxiliary y.
        for i, x in enumerate(sorted(rng.sample(range(9, 23), 5))):
            y = rng.choice([1, 1, 1, 8, 3])
            z = 30 + 2*i
            G.add_edges_from([(x,z), (z,y), (z,z+1), (z+1,y)])
        lengths = {len(p)-1 for p in nx.all_simple_paths(G, 0, 23)}
        assert 23 in lengths and any(k + 1 in lengths for k in lengths)
        assert max(lengths) <= 23 + 5*3
        counts['ordinary prices in ear graphs'] += len(lengths)


def scale():
    for emin in range(12, 100):
        # Integer logarithm units chi*log n. M=n^m in these units.
        assert 3*(emin-2) >= 2*emin+3
        assert emin-7 > 0
        assert -10+7 < 0 and -10+1 < -2 < -1
        counts['coarse budgets'] += 1


if __name__ == '__main__':
    survival()
    uneven()
    ears()
    scale()
    for k, v in sorted(counts.items()):
        print(k, v)
