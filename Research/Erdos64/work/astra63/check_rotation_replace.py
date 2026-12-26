"""Port-preserving replacement controls on the fourteen-vertex tail."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from check_rotation_core import graph, cycle_lengths


ports = (1, 8, 9, 10, 11, 12, 13, 14)
source = graph(range(1, 15), [
    (1, 2), (2, 3), (6, 7), (4, 5), (1, 7), (3, 6), (2, 5), (4, 7),
    (3, 8), (8, 9), (9, 4), (5, 10), (10, 11), (11, 12), (12, 13),
    (13, 14), (14, 6)])
assert all(len(source[i]) == 3-(i in ports) for i in source)


def subsets(L):
    for k in range(len(L)+1):
        yield from combinations(L, k)


def passages(g, T):
    pairs = {}

    def grow(start, x, seen):
        if x in T and x > start:
            pairs.setdefault((start, x), []).append(seen)
        for y in g[x]:
            if y not in seen:
                grow(start, y, seen | {y})

    for i in T:
        grow(i, i, {i})
    return pairs


def systems(g, T):
    # Every disjoint path collection. Its signature retains the
    # endpoint pairing and the sum, permitting unused ports inside.
    pairs = passages(g, T)
    result = {}

    def extend(pattern, choices, blocked):
        if pattern:
            result.setdefault(pattern, set()).add(len(blocked)-len(pattern))
        for i, j in combinations(choices, 2):
            for S in pairs.get((i, j), []):
                if S.isdisjoint(blocked):
                    extend(pattern+((i, j),),
                           [x for x in choices if x > i and x != j], blocked | S)

    extend((), T, set())
    return result


original = systems(source, ports)
one = {pair: original[(pair,)] for pair in combinations(ports, 2)}
links = [e for e in one if 1 in one[e]]
common = [e for e in one if 2 in one[e]]
assert links == [(8, 9), (10, 11), (11, 12), (12, 13), (13, 14)]
assert common == [(10, 12), (11, 13), (12, 14)]


def possible(g, T):
    if {4, 8} & set(cycle_lengths(g)):
        return False
    return all(len(W)-1 in one[e]
               for e, paths in passages(g, T).items() for W in paths)


def boundary(T, I, exception):
    # Enumerate the neighborhoods in T of the additional sites I,
    # up to permutation of I. T itself may have excess degree.
    for rim in subsets([e for e in links if set(e) <= set(T)]):
        H = graph(T, rim)
        choices = [(i, j) for i, j in common if i in T and j in T and not (H[i] & H[j])]
        for doubles in subsets(choices):
            minimum = {v: 2-len(H[v])-(v == exception) for v in T}
            for i, j in doubles:
                minimum[i] -= 1
                minimum[j] -= 1
            required = list(doubles)+[(v,) for v in T for _ in range(minimum[v])]
            for k in range(len(I)-len(required)+1):
                for extra in combinations_with_replacement(T, k):
                    labels = required+[(v,) for v in extra]
                    yield list(rim)+[(x, v) for x, group in zip(I, labels) for v in group]


def interior(T, I, initial, exception, counts):
    # Stop as soon as a forbidden path or cycle is found. None
    # can disappear on adding further edges.
    G = graph(T+I, initial)
    if not possible(G, T):
        return
    counts['partial'] += 1
    def finish(pos):
        deficit = sum(max(0, 3-len(G[i])) for i in I[:pos])
        if deficit > int(exception == 0):
            return
        if pos == len(I):
            raise AssertionError((T, I, G))
        i = I[pos]
        for L in subsets(I[pos+1:]):
            if deficit+max(0, 3-len(G[i])-len(L)) > int(exception == 0):
                continue
            for j in L:
                G[i].add(j)
                G[j].add(i)
            counts['rows'] += 1
            if possible(G, T):
                finish(pos+1)
            for j in L:
                G[i].remove(j)
                G[j].remove(i)
    finish(0)


def unrestricted_prices():
    counts = Counter()
    for omit in [None, *ports]:
        T = tuple(v for v in ports if v != omit)
        for exception in ([-1] if omit is not None else [0, *T]):
            for n in range(14-len(T)):
                I = tuple(range(2, 2+n))
                assert set(T).isdisjoint(I)
                for initial in boundary(T, I, exception):
                    counts['boundary'] += 1
                    interior(T, I, initial, exception, counts)
    print('single-path tests', sorted(counts.items()), 'smaller replacements 0')


def cyclic_orders(T):
    for P in permutations(T):
        if P[0] == min(T) and P[1] < P[-1]:
            yield list(zip(P, P[1:]+P[:1]))


def rings():
    for omit in ports:
        T = tuple(x for x in ports if x != omit)
        for E in cyclic_orders(T):
            yield T, E
    for Q in combinations(ports, 3):
        for E in cyclic_orders(tuple(x for x in ports if x not in Q)):
            yield ports, next(cyclic_orders(Q))+E


def bipartite_prices():
    colors = [set(U) for U in subsets(ports) if 14 not in U and len(U) in (1, 4, 7)]
    assert len(colors) == 43
    count = 0
    singles = 0
    for T, E in rings():
        count += 1
        ok = colors
        sys = systems(graph(T, E), T)
        for pattern in sorted(sys, key=len):
            missing = sys[pattern]-original.get(pattern, set())
            if missing:
                ends = {x for pair in pattern for x in pair}
                ok = [U for U in ok if all((w+len(U & ends)) % 2 == 1 for w in missing)]
            if not ok:
                if len(pattern) == 1:
                    singles += 1
                break
        assert not ok
    assert count == 3552
    print('bipartite exterior', len(colors), 'colorings,', count, 'ring choices,',
          singles, 'fail for all colorings already on single paths, passing choices 0')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    unrestricted_prices()
    bipartite_prices()
