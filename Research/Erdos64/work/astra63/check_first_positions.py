"""First positions. Finite independent controls of local route and rail identities."""
from collections import Counter
from itertools import combinations, product
from random import Random

tot = Counter()


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        assert i != j and i not in adj[j]
        adj[i].add(j)
        adj[j].add(i)
    return adj


def simple(adj, start, end):
    path = [start]
    used = {start}

    def search(x):
        if x == end:
            yield tuple(path)
            return
        for y in adj[x] - used:
            path.append(y)
            used.add(y)
            yield from search(y)
            used.remove(y)
            path.pop()

    return search(start)


def cycles_at(adj, x):
    for y, z in combinations(sorted(adj[x]), 2):
        rem = [a - {x} for a in adj]
        for p in simple(rem, y, z):
            yield (x,) + p


def prices(paths):
    return {len(p) - 1 for p in paths}


def shifts(s, c):
    return {i + c for i in s}


def check_piece(n, edges):
    P = graph(n, edges)
    old = list(simple(P, 0, 1))
    if not old:
        return
    old_cycles = [list(cycles_at(P, e)) for e in (0, 1)]
    X, Z = n, n + 1
    leads = [(X, 0), (Z, 1)]
    tot['pieces'] += 1
    tot['old_paths'] += len(old)
    for v in range(1, n):
        aug = graph(n + 2, edges + leads + [(X, v)])
        new = [p for p in simple(aug, X, Z) if p[1] == v]
        assert prices(new) == shifts(prices(simple(P, v, 1)), 2)
        assert {len(p) for p in cycles_at(aug, X)} == shifts(prices(simple(P, 0, v)), 2)
        tot['arbitrary_vertices'] += 1
    for v, w in product((2, 3), (4, 5)):
        aug = graph(n + 2, edges + leads + [(X, v), (Z, w)])
        by = {(j, k): set() for j in (0, v) for k in (1, w)}
        for p in simple(aug, X, Z):
            by[p[1], p[-2]].add(len(p) - 1)
        for j, k in by:
            assert by[j, k] == shifts(prices(simple(P, j, k)), 2)
        expect = {key: set() for key in by}
        for p in old:
            if p[1] == v:
                a = -1
            elif v in p:
                a = None
            else:
                a = 1
            if p[-2] == w:
                b = -1
            elif w in p:
                b = None
            else:
                b = 1
            oldprice = len(p) + 1
            expect[0, 1].add(oldprice)
            if a is not None:
                expect[v, 1].add(oldprice + a)
            if b is not None:
                expect[0, w].add(oldprice + b)
            if a is not None and b is not None:
                expect[v, w].add(oldprice + a + b)
        assert by == expect
        for end, x, z in ((0, X, Z), (1, Z, X)):
            newcycles = list(cycles_at(aug, x))
            singles = Counter(len(p) for p in newcycles if z not in p)
            together = Counter(len(p) for p in newcycles if z in p)
            assert singles == Counter([3] + [len(p) + 1 for p in old_cycles[end]])
            assert together == Counter(len(p) + 2 for p in old_cycles[end]
                                       if 1 - end in p)
            tot['single_cycles'] += sum(singles.values())
            if end == 0:
                tot['double_cycles'] += sum(together.values())
        tot['four_cells'] += 1

def rails(moves, extra):
    # One private subdivision per rung encodes the crossings.
    # Incidences paid by internal extra edges count only in the degree test.
    pairs = [(0, 1)]
    depth = [0]
    nxt = 2
    edges = []
    for step in moves:
        cur = list(pairs[-1])
        for side in step:
            edges.append((cur[side], nxt))
            cur[side] = nxt
            nxt += 1
        pairs.append(tuple(cur))
        depth.append(depth[-1] + len(step))
    assert nxt == 2 + depth[-1]
    for i, (a, b) in enumerate(pairs):
        edges.extend([(a, nxt + i), (b, nxt + i)])
    G = graph(nxt + len(pairs), edges)
    deg = [len(G[x]) for x in range(nxt)]
    for i, side in extra:
        deg[pairs[i][side]] += 1
    assert min(deg) >= 2 and deg.count(2) <= 1
    seen = set()
    for i in range(len(pairs)):
        for p in cycles_at(G, nxt + i):
            rungs = sorted(x - nxt for x in p if x >= nxt)
            assert len(rungs) == 2
            a, b = rungs
            assert len(p) == 4 + depth[b] - depth[a]
            if i == a:
                assert (a, b) not in seen
                seen.add((a, b))
    assert seen == set(combinations(range(len(pairs)), 2))
    tot['rail_diagrams'] += 1
    tot['rail_circuits'] += len(seen)


def main():
    assert __debug__
    rng = Random(64)
    for n in (6, 7, 8):
        other = list(combinations(range(2, n), 2))
        count = 1 << len(other)
        masks = range(count) if n < 8 else rng.sample(range(count), 256)
        for mask in masks:
            edges = [(0, 2), (0, 3), (1, 4), (1, 5)]
            edges += [e for i, e in enumerate(other) if mask >> i & 1]
            check_piece(n, edges)
    for steps in range(1, 8):
        for moves in product(((0,), (1,), (0, 1)), repeat=steps):
            if len(moves[-1]) != 1:
                continue
            rails(moves, [(0, 0), (0, 1)])
            if steps >= 2 and moves[0] == (0,):
                rails(moves, [(0, 0)])
    for length, moves in ((1, [(0,)]), (2, [(0, 1)]), (3, [(0, 1), (0,)])):
        for mask in range(16):
            extra = [(end, side) for pos, (end, side) in enumerate(
                     product((0, len(moves)), (0, 1))) if mask >> pos & 1]
            if length == 1 and len({side for end, side in extra}) != 2:
                continue
            if length > 1 and len(extra) < length + 1:
                continue
            rails(moves, extra)
    for key in sorted(tot):
        print(key, tot[key])
    print("All identities passed with assertions enabled.")


if __name__ == '__main__':
    main()
