"""Finite arithmetic and physical-routing controls, Python standard library only.

The synthetic routing arms can have low internal degrees. They test cycle
classification, never the forced-dyadic or one-defect hypotheses.
"""
from collections import defaultdict
from itertools import product, combinations


def qceil(x):
    return 1 << (x - 1).bit_length()


def numerical(n, B):
    labels = [0] + [i for i in range(1, n + 1) if i % 6]
    H = defaultdict(set)
    for i, j in combinations(range(1, n + 1), 2):
        a, b = (i if i % 6 else 0), (j if j % 6 else 0)
        H[a, b].add(4 + j - i)
        H[b, a].add(4 + j - i)
    Z = 16 * (B + n + 2)
    R = qceil(4096 * (n + 1) * Z)
    stages = []
    shifts = range(B + 1)

    def stage():
        Q = (32 ** (len(stages) + 1)) * R
        data = defaultdict(set)
        stages.append((Q, data))
        return Q, data

    reg = labels[1:]
    K = 4
    groups = [(range(4), 1)]
    while K <= n + 4:
        groups.append((range(K, min(2 * K, B + 1)), K))
        K *= 2
    groups.append((range(K, B + 1), 0))
    for group, div in groups:
        for rem in range(5 if div else 1):
            Q, data = stage()
            for i in reg:
                if not div or (i // div) % 5 == rem:
                    data[i].update(Q - t for t in group)

    def cell(data, Q, c, left, right, both=False):
        for i in left:
            if i % 6:
                data[i].add(3 * Q // 8 + c * Z + i)
        for j in right:
            if j % 6:
                data[j].update(5 * Q // 8 - c * Z - j - s
                               for s in range(-n, B + n + 1) if both or s != 4)

    Q, data = stage()
    for i in reg:
        cell(data, Q, i, [i], [i], True)
    intervals = [list(range(1, n + 1))]
    while intervals:
        Q, data = stage()
        nxt = []
        for c, seq in enumerate(intervals, 1):
            cut = len(seq) // 2
            l, r = seq[:cut], seq[cut:]
            cell(data, Q, c, l, r)
            nxt += [t for t in (l, r) if len(t) > 1]
        intervals = nxt

    for r in range(4):
        Q, data = stage()
        for t in shifts:
            key = (3 if t > 2 and t % 3 == 2 else t % 3)
            if 2*t not in H[0, 0] and key == r:
                data[0].add(Q - t)
    Q, data = stage()
    data[0].add(3 * Q // 8)
    data[0].update(5 * Q // 8 - t for t in shifts if t not in H[0, 0])
    Q, data = stage()
    data[0].add(3 * Q // 8)
    for i in reg:
        data[i].update(5 * Q // 8 - t for t in shifts if t not in H[0, i])

    # Independent recovery of every realized shift from same-stage sums.
    # The cross-stage bounds below verify that all other pairs miss.
    unary = {i: {0} for i in labels}
    pair = {(i, j): {0} for i in labels for j in labels if i <= j}
    prev = 19 * R // 8
    for Q, data in stages:
        for i in data:
            for a in data[i]:
                assert qceil(a + R) > a + prev + B
                D = qceil(a)
                if D - a <= B:
                    unary[i].add(D - a)
        for i in data:
            for j in data:
                if i > j or not data[i] or not data[j]:
                    continue
                start = min(data[i]) + min(data[j])
                if qceil(start) > max(data[i]) + max(data[j]) + B:
                    continue
                for a in data[i]:
                    for b in data[j]:
                        t = qceil(a + b) - a - b
                        if t <= B:
                            pair[i, j].add(t)
        prev = max([prev]+[a for vs in data.values() for a in vs])
    S = qceil(n**4 * Q)
    assert prev + B < 4 * Q and S > 9 * Q
    assert 2 * (19 * R // 8) + B < 8 * R
    assert 2 * (11 * R // 8) + B < 4 * R
    assert (11 + 19) * R // 8 + B < 4 * R
    # Three or more initial-interval terms fill their hull.
    for k in range(3, 100):
        assert k * 3 * R // 8 >= R
        assert qceil(k * R + n + 6) <= k * 19 * R // 8
    for i in labels:
        assert unary[i] == {t for t in shifts if 2*t not in H[i, i]}
        for j in labels:
            if i <= j:
                assert pair[i, j] == set(shifts) - H[i, j], (n, i, j)
    return (len(labels) + len(pair)) * (B + 1)


def links():
    # Each path has one base bare step plus one per uncharged spare,
    # or one raw edge with zero to two bare neighbors plus spare.
    count = 0
    variants = [(0, 1 + s, s) for s in range(2)]
    for bare in range(4):
        variants.append((1, bare, int(bare == 3)))
    for (r, i, s), (q, j, t) in product(variants, repeat=2):
        if s + t > 1:
            continue
        if r + q:
            assert i + j < 5 * (r + q)
        else:
            assert i != j or i == 1
        count += 1
    for raw, bare, _ in variants:
        if (bare - 2 * raw) % 3 == 0:
            assert raw and bare == 2
            for outer in product((1, 2), repeat=4):
                if sum(outer) <= 5:
                    assert bare + min(sum(outer[:2]), sum(outer[2:])) < 5
                    count += 1
    for h in range(3, 1024):
        D = [h-i for i in (1, -1, 2, -2)]
        assert len(set(D)) == 4 and min(D) > 0 and max(D) < 2*h
        assert all((x - (2*h-x)) % 6 for x in D)
        count += 1
    return count


def cycles(d, drop, fuse):
    # All cycles are enumerated as sets of physical edges, with length.
    edges = set()
    counter = d + 3
    y, w = d+1, d+2

    def fresh():
        nonlocal counter
        counter += 1
        return counter

    def add(a, b):
        e = tuple(sorted((a, b)))
        assert e not in edges and a != b
        edges.add(e)

    for i in range(d):
        add(i, i+1)
    if fuse:
        add(w, y)
    choices = {}
    for i in range(d+1):
        if i == drop:
            continue
        shift = fuse and i in (0, d)
        a, b = (i if shift else fresh()), fresh()
        if not shift:
            add(i, a)
        add(b, w if shift else y)
        choices[i] = (2 + i % 2, 4 + i % 3)
        for price in choices[i]:
            last = a
            for _ in range(price-1):
                nxt = fresh()
                add(last, nxt)
                last = nxt
            add(last, b)
    adj = defaultdict(set)
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    circ = set()
    for start in adj:
        todo = [(start,)]
        while todo:
            path = todo.pop()
            for b in adj[path[-1]]:
                if b == start and len(path) >= 3:
                    if path[1] < path[-1]:
                        circ.add(path)
                elif b > start and b not in path:
                    todo.append(path + (b,))
    return circ, choices


def fusion():
    total = 0
    for d in range(3, 10):
        orig, _ = cycles(d, None, False)
        old = {len(c) for c in orig}
        for drop in ([None] + (list(range(1, d)) if d >= 4 else [])):
            obtained, P = cycles(d, drop, True)
            y, w = d + 1, d + 2
            expected = set()
            for a, b in product(P[0], P[d]):
                expected.add(d + a + b + 2)
                for k, l in combinations([v for v in P if v not in (0,d)], 2):
                    expected.update(d-(l-k)+a+b+u+v+6 for u,v in product(P[k], P[l]))
            got = set()
            for c in obtained:
                if w in c and all({i,j} != {w,y} for i,j in zip(c,c[1:]+c[:1])):
                    got.add(len(c))
                else:
                    assert len(c) in old
                total += 1
            assert expected == got
    return total


def colored_sites():
    # Incidence matrices, enumerated up to permutation of the right class.
    # A row of that class is a subset of >=2 left neighbors. In C4-free
    # graphs any two rows intersect in <=1, so repeated rows are impossible.
    count = graphs = noncycles = 0
    for a in range(3, 6):
        rows = [set(x) for d in range(2, a+1) for x in combinations(range(a), d)]
        def rec(start, chosen):
            if len(chosen) >= a:
                yield chosen
            if len(chosen) >= 6:
                return
            for j in range(start, len(rows)):
                if all(len(r & rows[j]) <= 1 for r in chosen):
                    yield from rec(j+1, chosen+[rows[j]])
        for chosen in rec(0, []):
            adj = [set() for _ in range(a + len(chosen))]
            for j, row in enumerate(chosen, a):
                for i in row:
                    adj[i].add(j)
                    adj[j].add(i)
            if any(len(row)<2 for row in adj):
                continue
            def connected_away(v):
                todo = [int(v == 0)]
                seen = set(todo) | {v}
                while todo:
                    w = todo.pop()
                    for x in adj[w]-seen:
                        todo.append(x)
                        seen.add(x)
                return len(seen) == len(adj)
            if not all(connected_away(v) for v in range(len(adj))):
                continue
            graphs += 1
            bi = [i for i, row in enumerate(adj) if len(row) == 2]
            noncycles += len(bi) < len(adj)
            def offers(i,j):
                todo = [(i,)]
                lengths = set()
                while todo:
                    p = todo.pop()
                    if p[-1] == j:
                        cost = len(p)-1
                        if any(cost+d in lengths for d in [-4,-2,2,4]):
                            return True
                        lengths.add(cost)
                    else:
                        todo.extend(p+(x,) for x in adj[p[-1]] if x not in p)
                return False
            links = [(i,j) for i,j in combinations(bi, 2) if offers(i,j)]
            for k in range(min(3, len(bi)-2)+1):
                for unmarked in combinations(bi, k):
                    assert any(i not in unmarked and j not in unmarked for i,j in links)
                    count += 1
    assert graphs > noncycles > 0
    return graphs, noncycles, count


if __name__ == "__main__":
    tests = [(12, 16), (13, 19), (18, 25), (24, 28), (29, 75), (36, 80)]
    print("table shifts and type pairs", sum(numerical(n,B) for n,B in tests))
    print("deepest-node and cycle-offset checks", links())
    print("synthetic fused simple cycles", fusion())
    print("bipartite blocks, noncycles, color choices", *colored_sites())


    count = 0
    for c in range(1, 10001):
        if c % 3 == 0:
            continue
        D = qceil(2*c+1)
        while D % 6 != 2*c % 6:
            D *= 2
        assert 0 < (D - 2*c) <= 6*c and (D - 2*c) % 6 == 0
        count += 1
    print("step-six price tests", count)
