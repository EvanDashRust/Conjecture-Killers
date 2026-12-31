"""Finite checks for quantitative_strip_partition.md.

The large-scale and actual graph theorems are written inputs. This
replay tests envelope thresholds, thinning and end realizations on
integer synthetic data with deliberate ties and hub overlaps.
"""
from itertools import combinations, product
from random import Random

rng = Random(165860)


def envelope_test():
    total = steps = peeled = cores = 0
    # Small constants only in this local replay. A "core" below is the
    # central interval between first and last small-step runs.
    r, R, T, Q = 8, 500, 3000, 5
    for _ in range(1500):
        x = y = 0
        links = []
        for j in range(rng.randrange(80, 280)):
            x += rng.choice((0, 0, 18, 31, 68, 130, 450, 700, 800, 3800))
            y += rng.choice((0, 5, 9, 25, 81, 310, 531, 780, 1200))
            links.append((x + rng.randint(-4, 4), y + rng.randint(-4, 4)))
        links.sort(key=sum)
        a = []
        for x, y in links:
            u, v = a[-1] if a else (x, y)
            a.append((max(x, u), max(y, v)))
            assert 0 <= a[-1][0] - x <= 2*r
            assert 0 <= a[-1][1] - y <= 2*r
        anchors = [0]
        for i, (x, y) in enumerate(a):
            u, v = a[anchors[-1]]
            if min(x - u, y - v) >= R:
                anchors.append(i)
        big = []
        for i, j in zip(anchors, anchors[1:] + [len(a)-1]):
            u, v = a[i]
            for k in range(i, j):
                assert min(a[k][0] - u, a[k][1] - v) < R
                total += 1
            if (i, j) == (anchors[-1], len(a)-1):
                continue
            big.append(max(a[j][0] - u, a[j][1] - v) > T)
        count = len(big)
        assert sum(big) * T <= sum(a[-1]) - sum(a[0])
        starts = [i for i in range(count - Q + 1) if not any(big[i:i + Q])]
        left, right = (starts[0], starts[-1] + Q) if starts else (0, 0)
        if right - left < 2 * Q:
            left = right = 0
        else:
            assert not any(big[left:left + Q])
            assert not any(big[right - Q:right])
            for k in (0, 1):
                assert a[anchors[right]][k] - a[anchors[left]][k] >= 2 * Q * R
            cores += 1
        exterior = count - (right - left)
        assert exterior <= Q * (4 + sum(big))
        steps += count
        peeled += exterior
    print("envelope entries, full steps, peeled full steps, cores",
          total, steps, peeled, cores)


def crossing_test():
    # Four-tip pair order, repeated source-bin inverse targets.
    layouts = []
    letters = ("x", "y", "a", "b")
    match = {0: 5, 1: 4, 2: 7, 3: 6}
    match.update({v: k for k, v in match.items()})
    for order in ("xyab", "abxy", "bxya"):
        p = [2 * letters.index(v) + u for v in order for u in (0, 1)]
        links = {p[i]: p[i+1] for i in range(1, 7, 2)}
        links.update({v: k for k, v in links.items()})
        q = [p[0]]
        for k in range(7):
            q.append((match if k % 2 == 0 else links)[q[-1]])
        assert len(set(q)) == 8 and q[-1] == p[-1]
        layouts.append(order)
    print("prescribed-end four-link orders checked", len(layouts))


def is_path(edges, s, t):
    graph = {}
    for a, b in edges:
        assert a != b
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    if s not in graph or t not in graph:
        return False
    if any(len(vs) != 2 - (x in (s, t)) for x, vs in graph.items()):
        return False
    seen = {s}
    todo = [s]
    while todo:
        for v in graph[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen == set(graph)


def physical(m, hubs, moves, distances, roles, hpos, bits, stats):
    # Every segment has 96 original edges.
    def base(e):
        return (e + 1)//2

    def pos(e, d=0):
        i, j = divmod(e, 2)
        return hubs[i+1][0] - d if j else hubs[i][1] + d

    def segment(a, b):
        return [(j, j + 1) for j in range(min(a, b), max(a, b))]

    edges = []
    arrivals = [[0]] + [[] for _ in range(m-1)] + [[hubs[-1][1]]]
    cut = [0] * (2*m)
    suppress = set()
    fresh = -1
    for e, d in enumerate(distances):
        if bits[e] and e not in roles:
            cut[e] = d
            edges.extend([(pos(e, d), fresh), (fresh, hpos[e])])
            fresh -= 1
            arrivals[moves[e]].append(hpos[e])
    for y, (x, a2, b2) in roles.items():
        stats[bits[x] + 2 * bits[y]] += 1
        if not bits[y]:
            continue
        cut[y] = b2
        edges.extend([(pos(y, b2), fresh), (fresh, pos(x, a2))])
        fresh -= 1
        if bits[x]:
            edges.extend(segment(pos(x), pos(x, a2)))
            arrivals[base(x)].append(pos(x))
        else:
            cut[x] = a2
            suppress.add(base(x))
    for e in range(2 * m):
        if cut[e] == 0:
            arrivals[base(e)].append(pos(e))
    for i in range(m):
        edges.extend(segment(pos(2*i, cut[2*i]), pos(2*i+1, cut[2*i+1])))
    for i, where in enumerate(arrivals):
        if i in suppress:
            assert not where and i not in (0, m)
        else:
            assert len(where) == 2
            edges.extend(segment(*where))
    N = hubs[-1][1]
    assert is_path(edges, 0, N) and len(edges) < N
    loss = N - sum(min(x, y) >= 0 for x, y in edges)
    assert 0 < loss <= sum(cut) + N - 96 * m
    return len(suppress)


def hub_test():
    total = multi = 0
    stats = [0] * 4
    for _ in range(600):
        m = rng.randrange(1, 7)
        hubs = []
        s = 0
        for i in range(m + 1):
            hubs.append((s, s + rng.randrange(8)))
            s = hubs[-1][1] + 96
        orig = [(e+1)//2 for e in range(2*m)]
        moves = [rng.choice([j for j in range(m + 1) if j != site])
                 for site in orig]
        distances = [rng.randrange(19, 34) for _ in orig]
        roles = {}
        free = list(range(m))
        while free:
            i = rng.choice(free)
            free.remove(i)
            others = [j for j in free if abs(j - i) >= 2]
            if not others or rng.random() < .12:
                continue
            j = rng.choice(others)
            free.remove(j)
            for k in (0, 1):
                if rng.random() < .10:
                    continue
                x, y = 2*i + k, 2*j + 1 - k
                if rng.randrange(2):
                    x, y = y, x
                moves[y] = orig[x]
                roles[y] = (x, rng.randrange(5, 16), rng.randrange(6, 18))
        hpos = [rng.randint(*hubs[z]) for z in moves]
        npaths = 1  # original
        for bits in product((0, 1), repeat=2 * m):
            if not any(bits):
                continue
            a = [moves[e] if v else orig[e] for e, v in enumerate(bits)]
            edges = list(zip(a[::2], a[1::2]))
            if any(u == v for u, v in edges):
                continue
            if {0, m} - set(a) or set(a) != set(range(m + 1)):
                continue
            if not is_path(edges, 0, m):
                continue
            npaths += 1
            deleted = physical(m, hubs, moves, distances, roles, hpos, bits, stats)
            multi += deleted >= 2
            total += 1
        assert npaths % 2 == 0
    print("nonidentity full layouts, multiple suppressions", total, multi)
    print("mixed states unchanged, star, rung, both", *stats)


if __name__ == "__main__":
    crossing_test()
    envelope_test()
    hub_test()
