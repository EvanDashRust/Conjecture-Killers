"""Checks on internal trees and on the three-power arithmetic threshold."""
from collections import Counter
from itertools import combinations, product


def canon(edges, n):
    def enc(i, p=-1):
        sons = [enc(j, i) for j in range(n) if j != p and edge(i, j) in edges]
        return '(' + ''.join(sorted(sons)) + ')'
    return min(enc(r) for r in range(n))


def edge(i, j):
    return (min(i, j), max(i, j))


def trees(stop):
    ts = [set()]
    for n in range(1, stop + 1):
        yield n, ts
        ns = {}
        for t in ts:
            for i in range(n):
                t2 = t | {(i, n)}
                ns[canon(t2, n+1)] = t2
        ts = list(ns.values())


def construction(T, adj, k):
    n = len(adj)
    B, U, D = ({i for i in range(n) if k[i] == a} for a in (2, 1, 0))
    if n >= 2:
        assert len(B) >= len(D) + 2
    ue = [e for e in sorted(T) if set(e) <= U]
    noniso = set().union(*map(set, ue))
    singles = U - noniso
    # Delete edges while retaining every initially nonisolated U.
    for e in ue[:]:
        if set(e) <= set().union(*(set(p) for p in ue if p != e)):
            ue.remove(e)
    us = {i: set() for i in noniso}
    for i, j in ue:
        us[i].add(j)
        us[j].add(i)
    assert all(us.values())
    groups = {i: set() for i in B}
    for i in noniso:
        if len(us[i]) > 1 or (len(us[next(iter(us[i]))]) == 1 and i < next(iter(us[i]))):
            groups[i] = us[i]
    for i in sorted(singles):
        if adj[i] & B:
            groups[min(adj[i] & B)].add(i)
            singles.remove(i)
    for j in sorted(D):
        if len(adj[j] & singles) >= 2:
            groups[j] = adj[j] & singles
            singles -= groups[j]
    claimed = set()
    for i, spokes in groups.items():
        assert spokes <= adj[i] and spokes <= U
        assert i not in claimed and not (spokes & claimed)
        assert k[i] + len(spokes) >= 2
        claimed |= {i} | spokes
    assert set(range(n)) - D == (claimed - D) | singles
    assert not (singles & claimed)
    unclaimed_d = set()
    for i in singles:
        assert adj[i] <= (D - claimed) - unclaimed_d
        assert len(adj[i]) >= 2
        unclaimed_d |= adj[i]
    assert len(D & set(groups)) + 2 * len(singles) <= len(D)
    return groups, len(singles)


def allowed_colors(T, adj, k):
    # One bare terminal edge per nonempty bunch at most.
    # For each core coloring, enumerate independent sets of nonempty bunches
    # at pairwise bare distance greater than two.
    nodes = range(len(k))
    for bare in product((False, True), repeat=len(T)):
        bare_t = {e for e, b in zip(sorted(T), bare) if b}
        near = [{i} | {j for j in adj[i] if edge(i, j) in bare_t} for i in nodes]
        empty = [i for i in nodes if k[i]]
        conflicts = {i: {j for j in empty if near[i] & near[j]} for i in empty}
        def choose(remaining, chosen):
            if not remaining:
                yield bare_t, chosen
                return
            first = min(remaining)
            yield from choose(remaining - {first}, chosen)
            yield from choose(remaining - conflicts[first], chosen | {first})
        yield from choose(set(empty), set())


def score(groups, k, bare_t, bare_l):
    total, worst = 0, 10
    for i, spokes in groups.items():
        arms = [1] * k[i]
        if i in bare_l:
            arms[0] = -1
        for j in spokes:
            arms.append((1 - 2*(edge(i, j) in bare_t)) + (1 - 2*(j in bare_l)))
        w = 1 + sum(arms)
        assert w >= (k[i] - 1)
        p = sum(sorted(arms)[:2])
        assert p >= -2
        total += w
        worst = min(worst, p)
    return total, worst


def packing(stop=8):
    tot = Counter()
    for n, ts in trees(stop):
        if n == 1:
            continue
        counts = Counter()
        margins = Counter()
        for t in ts:
            adj = [{j for j in range(n) if edge(i, j) in t} for i in range(n)]
            for k in product(*(range(max(3-len(a), 0), 3) for a in adj)):
                groups, sing = construction(t, adj, k)
                counts['structures'] += 1
                for bt, bl in allowed_colors(t, adj, k):
                    w, p = score(groups, k, bt, bl)
                    assert w >= 2*sing + 2
                    margins[w-2*sing] += 1
                    counts['tested'] += 1
                    counts['uncovered'] += (sing > 0)
                    counts['deficit2'] += (p == -2)
        print('internal nodes', n, 'free trees', len(ts), dict(counts),
              'least surplus', min(margins, default='n/a'))
        tot.update(counts)
    # n = 1 uses at least 3 leaf edges; the above clipping at 2 excludes it.
    k = (3,)
    for bl in (set(), {0}):
        assert score({0: set()}, k, set(), bl)[0] >= 2
    print('all n>=2', dict(tot))


def threshold():
    # Worst all k=3 lower arithmetic. The band gap binds only at L odd.
    tight = []
    for L in range(2, 501):
        for j in range(1, 16):
            D = 1 << j
            if D < max(5, 2*L):
                continue
            r = min(L-1, D-2*L)
            assert 3*r + 2 <= D
            if 3*r + 2 < D:
                continue
            assert D == 3*L - 1 and L % 2 == 1
            # The only surviving arithmetic case would have y <= 1.
            # A split between closest unit portions costs at most L. Its
            # two-pair circuit has too few units for the required lower test.
            assert all(y + L < 2*r + 1 for y in (0, 1))
            tight.append((D,L))
    print('three-pair raw equality at (D,L)', tight)


if __name__ == '__main__':
    assert __debug__
    packing()
    threshold()
