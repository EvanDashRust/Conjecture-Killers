"""Finite controls for path_forest_cost.md. Python 3.10+, no packages."""
from collections import Counter, deque
from itertools import combinations, product
from random import Random
assert __debug__


def edge(a, b):
    return min(a, b), max(a, b)


def adjacency(n, E):
    G = [set() for _ in range(n)]
    for a, b in E:
        G[a].add(b)
        G[b].add(a)
    return G


def reachable(G, start, allowed, skip=None):
    seen = {start}
    todo = [start]
    while todo:
        v = todo.pop()
        for w in G[v] & allowed - seen:
            if skip != edge(v, w):
                seen.add(w)
                todo.append(w)
    return seen


def check_cover(n, T, extra, stats):
    # Validate the spanning choice using the entire selected exterior
    # components. No small-size bound is inferred from those whole sets.
    V = set(range(n))
    tree = adjacency(n, T)
    G = adjacency(n, T | extra)
    on = {v for v in V if tree[v]}
    ends = {v for v in on if len(tree[v]) != 2}
    chains = []
    for a in ends:
        for w in tree[a]:
            path = [a, w]
            while w not in ends:
                w, = tree[w] - {path[-2]}
                path.append(w)
            if a < w:
                chains.append(path)
    assert sum(len(p)-1 for p in chains) == len(T)
    pieces = []
    outside = V - on
    while outside:
        U = reachable(G, min(outside), outside)
        outside -= U
        contacts = set().union(*(G[v] for v in U)) & on
        if len(contacts) > 1:
            pieces.append((contacts, {e for e in extra if set(e) & U}))
    pieces.extend((set(e), {e}) for e in extra if set(e) <= on)
    keep = set(T)
    internal = set()
    for path in chains:
        proj = {x: i for i, x in enumerate(path)}
        todo = deque(path)
        while todo:
            v = todo.popleft()
            for w in tree[v]:
                if w not in proj:
                    proj[w] = proj[v]
                    todo.append(w)
        intervals = {}
        for j, (sites, _) in enumerate(pieces):
            xs = sorted(proj[v] for v in sites)
            if xs[0] < xs[-1]:
                intervals[j] = xs[0], xs[-1]
        if not intervals:
            continue
        covered = set()
        for endpoint in [0, len(path)-1]:
            choices = [j for j, I in intervals.items() if endpoint in I]
            if choices:
                j = max(choices, key=lambda j: intervals[j][1]-intervals[j][0])
                keep.update(pieces[j][1])
                covered.update(range(*intervals[j]))
        need = set().union(*(set(range(*I)) for I in intervals.values())) - covered
        take = [j for j, I in intervals.items() if need & set(range(*I))]
        for j in take[:]:
            if not need - set().union(*(set(range(*intervals[u])) for u in take if u != j)):
                take.remove(j)
        take.sort(key=intervals.get)
        for i, j in enumerate(take):
            assert j not in internal
            internal.add(j)
            assert pieces[j][0] <= set(path[1:-1])
            if i > 1:
                assert intervals[take[i-2]][1] < intervals[j][0]
            keep.update(pieces[j][1])
        stats["interior intervals"] += len(take)
    H = adjacency(n, keep)
    for e in T:
        a, b = e
        assert (b in reachable(G, a, V, e)) == (b in reachable(H, a, V, e))
        stats["tree edge tests"] += 1
    stats["tree covers"] += 1


def bridge_tests(stats):
    # Two types of vertices: three base paths and three contact regions.
    n = 6
    E = [(i, j) for i in range(3) for j in range(3, n)]
    for multiplicities in product(range(3), repeat=len(E)):
        if min(sum(multiplicities[i::3]) for i in range(3)) < 2:
            continue
        G = adjacency(n, [e for e, k in zip(E, multiplicities) if k])
        b = sum(k == 1 and j not in reachable(G, i, set(range(n)), (i,j))
                for (i,j), k in zip(E, multiplicities))
        assert b <= 4
        stats["carrier bridge tests"] += 1


def example(t, s, stats):
    E = {(i, i+1): 10*s for i in range(t)}
    n = t+1
    for i in range(t-1):
        path = [i] + list(range(n, n+s-1)) + [i+2]
        n += s-1
        E.update({edge(a,b): 1 for a,b in zip(path, path[1:])})
    G = adjacency(n, E)
    true = price = bonus = (0, 0)
    K = 4200
    for a in range(n):
        todo = [(a, {a}, 0)]
        while todo:
            v, S, p = todo.pop()
            r = len(S)
            true = max(true, (r, p))
            price = max(price, (p, r))
            bonus = max(bonus, (p+K*(r-1), r))
            if a in G[v] and r >= 3:
                assert p + E[edge(a,v)] <= 21*r
                stats["oriented cycle tests"] += 1
            for w in G[v] - S:
                todo.append((w, S | {w}, p+E[edge(v,w)]))
    assert true[0] >= (t-1)*s and price[1] <= t+1+2*(s-1)
    assert 2*bonus[1] >= true[0]
    stats["weighted controls"] += 1


if __name__ == "__main__":
    stats = Counter()
    rng = Random(640720)
    for length in range(3, 7):
        n = 6
        T = {(i-1,i) for i in range(1, length)}
        E = sorted(set(combinations(range(n), 2)) - T)
        for mask in range(1 << len(E)):
            check_cover(n, T, {e for i,e in enumerate(E) if mask >> i & 1}, stats)
    for _ in range(1600):
        n = rng.randrange(7, 35)
        T = {(rng.randrange(i),i) for i in range(1, rng.randrange(4,n+1))}
        extra = {e for e in combinations(range(n), 2) if rng.randrange(n) < 3} - T
        check_cover(n, T, extra, stats)
    bridge_tests(stats)
    for t in range(3, 9):
        for s in range(2, 7):
            example(t, s, stats)
    for k in sorted(stats):
        print(k, stats[k])
    print("PASS local covering, bridge and price controls only")
