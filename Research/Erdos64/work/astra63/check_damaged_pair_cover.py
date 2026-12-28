"""Direct core circuit checks for damaged_pair_cover.md (Python 3.10+).

Independently enumerate all simple circuits including parallel pairs with
at most one jump per resource, on ordered sums of small actual unit blocks.
The offered intervals are synthetic and have additive endpoint excess.
No LP, tree decomposition, or circuit splitting is used in the test filter.
"""
from itertools import combinations
from random import Random
from collections import Counter


def core(rng):
    # Each block is an edge or a nondyadic polygon, with a random second
    # terminal. All its edges lie on some terminal route.
    adj = [[]]
    left, cuts = 0, []
    count = rng.randint(3, 7)
    for j in range(count):
        n = rng.choice((2, 2, 2, 2, 3, 3, 5, 6))
        poly = [left] + list(range(len(adj), len(adj)+n-1))
        adj.extend([] for _ in range(n-1))
        for i in range(1 if n == 2 else n):
            x, y = poly[i], poly[(i+1) % n]
            adj[x].append(y)
            adj[y].append(x)
        if j:
            cuts.append(left)
        left = rng.choice(poly[1:])
    return adj, left, cuts


def distances(adj):
    n = len(adj)
    lo, hi = [[n]*n for _ in adj], [[0]*n for _ in adj]
    for s in range(n):
        todo = [(s, 1 << s, 0)]
        while todo:
            i, used, y = todo.pop()
            lo[s][i] = min(lo[s][i], y)
            hi[s][i] = max(hi[s][i], y)
            for j in adj[i]:
                if not (used >> j & 1):
                    todo.append((j, used | (1 << j), y+1))
    return lo, hi


def compatible(adj, resources, stat):
    # Each circuit is attempted from one of its jumps, in the fixed
    # orientation of this jump. Stopping on the first failure suffices.
    jumps = [[] for _ in adj]
    for t, (tips, excess, pairs) in enumerate(resources):
        for x, y, l, u, r in pairs:
            jumps[x].append((t, y, l, u, r))
            jumps[y].append((t, x, l, u, r))

    longest = 0
    for k, (_, _, pairs) in enumerate(resources):
        for x, y, l, u, r in pairs:
            stack = [(y, (1 << x) | (1 << y), 1 << k, 0, l, u, r)]
            while stack:
                v, seen, types, units, lo, hi, paid = stack.pop()
                if v == x:
                    stat['circuits'] += 1
                    if 1 << (lo-1).bit_length() <= hi:
                        stat['hits'] += 1
                        return False
                    width = types.bit_count()
                    longest = max(longest, width)
                    if width <= 2:
                        assert units >= paid + 1
                        stat["lower_tight"] += units == paid + 1
                    continue
                for w in adj[v]:
                    if w == x or not (seen >> w & 1):
                        stack.append((w, seen | (1 << w), types, units+1, lo+1, hi+1, paid))
                for t, w, a, b, q in jumps[v]:
                    if t > k and not (types >> t & 1) and (w == x or not (seen >> w & 1)):
                        stack.append((w, seen | (1 << w), types | (1 << t),
                                      units, lo+a, hi+b, paid+q))

    assert longest <= 2
    stat["two_region"] += longest == 2
    return True


def still_cut(adj, cut, resources):
    # Restore all surviving contacts per resource and test actual connectivity.
    todo, seen = [0], {0, cut}
    while todo:
        v = todo.pop()
        points = set(adj[v])
        for tips, _, pairs in resources:
            if v in tips:
                points.update(tips)
        todo.extend(points-seen)
        seen.update(points)
    return len(seen) < len(adj)

def trial(adj, t, cuts, rng, stat):
    lo, hi = distances(adj)
    L = max(3, max(map(max, lo)))
    D = 1 << (3*L-2).bit_length()
    groups = []
    for _ in range(rng.randint(1, 4)):
        for _ in range(13):
            k = rng.choice((2, 2, 2, 3, 3, 4, 5))
            if k > len(adj):
                continue
            tips = rng.sample(range(len(adj)), k)
            costs = {v: rng.choice((-1, -1, 0, 0, 1, 2)) for v in tips}
            pairs = []
            for x, y in combinations(tips, 2):
                a = costs[x] + costs[y]
                bottom = (hi[x][y] + a + 2)//2
                top = lo[x][y] - 1
                if bottom > top:
                    break
                r = rng.randint(bottom, top)
                ell = D - r
                assert ell >= max(2*L, 5)
                assert D < ell + lo[x][y] <= 2*ell + a + hi[x][y] < 2*D
                pairs.append((x, y, ell, 2*ell+a, r))
            else:
                groups.append((tips, costs, pairs))
                break
    if not groups:
        return
    stat["families"] += 1
    if not compatible(adj, groups, stat):
        return
    listed = set().union(*(set(tips) for tips, _, _ in groups))
    z = sum(len(E) == 2 and v not in listed and v not in (0, t)
            for v, E in enumerate(adj))
    value = sum(1 + sum(A.values()) for _, A, _ in groups)
    assert value <= 2*z, (adj, groups, value, z)
    stat["admitted"] += 1
    stat["positive_bill"] += value > 0
    stat["binding"] += value == 2*z
    stat["some_two_short"] += any(u == 2*l - 2 for _, _, pairs in groups
                                    for _, _, l, u, _ in pairs)
    stat["three_or_more_contacts"] += any(len(a) >= 3 for a, _, _ in groups)
    stat["still_has_articulation"] += any(still_cut(adj, v, groups) for v in cuts)


def main():
    rng = Random(643541)
    stat = Counter()
    for _ in range(3600):
        trial(*core(rng), rng, stat)
    # A single pair joining the ends of a three-edge path actually
    # needs the unlisted sites in a contact estimate.
    adj = [[1], [0, 2], [1, 3], [2]]
    assert compatible(adj, [([0, 3], {0: 0, 3: 0}, [(0, 3, 14, 28, 2)])], stat)
    # The four-bivalent equality core makes the total budget tight at zero.
    S = [[1, 5, 2], [0, 2], [0, 1, 3], [2, 4], [3, 5], [4, 0]]
    A = {1: -1, 4: 0}
    z = sum(len(E) == 2 and v not in (3, 5) and v not in A for v, E in enumerate(S))
    assert compatible(S, [([1, 4], A, [(1, 4, 30, 59, 2)])], stat)
    assert 1 + sum(A.values()) == 2*z == 0
    stat['binding'] += 1
    # Parallel unit edge at the two-short boundary.
    assert compatible([[1], [0]], [([0, 1], {0: -1, 1: -1}, [(0, 1, 8, 14, 0)])], stat)
    for name in ('two_region', 'three_or_more_contacts', 'positive_bill',
                 'still_has_articulation', 'some_two_short', 'hits'):
        assert stat[name] > 0
    print("Core and interval controls", dict(sorted(stat.items())))


if __name__ == "__main__":
    assert __debug__
    main()
