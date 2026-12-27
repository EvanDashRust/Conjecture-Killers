"""Small circuit checks for turn_switches.md. No external dependencies."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def involutions(L):
    if not L:
        yield ()
        return
    for j in range(1, len(L)):
        if L[0]//4 == L[j]//4:
            continue
        for rest in involutions(L[1:j]+L[j+1:]):
            yield ((L[0], L[j]),)+rest


def classes(n, pairs):
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i, j in pairs:
        parent[root(j)] = root(i)
    name = {}
    return [name.setdefault(root(i), len(name)) for i in range(n)]


def states(n, modes):
    return [(i, i ^ modes[i//4]) for i in range(4*n) if i < i ^ modes[i//4]]


def touch(n, E, mode):
    parts = classes(4*n, list(E)+states(n, [mode]*n))
    touch_edges = []
    for i in range(n):
        other = 1 if mode != 1 else 2
        touch_edges.append((parts[4*i], parts[4*i+other]))
    return 1+max(parts), touch_edges


def mst(T, weights):
    m, edges = T
    costs = [sum(weights[j] for j in S)
             for S in combinations(range(len(edges)), m-1)
             if not max(classes(m, [edges[j] for j in S]))]
    low = min(costs)
    return low, costs.count(low)


def compatible(n, E):
    # The two pairings (xor 1, xor 2) both join inputs to outputs.
    # Thus around the four slots one side is {0,3}, the other {1,2}.
    constraints = [(a//4, b//4, 1 ^ (a%4).bit_count() % 2 ^ (b%4).bit_count() % 2)
                   for a, b in E]
    signs = {0: 0}
    for _ in range(n):
        for i, j, c in constraints:
            if i in signs:
                signs.setdefault(j, signs[i] ^ c)
            if j in signs:
                signs.setdefault(i, signs[j] ^ c)
    assert len(signs) == n
    return all(signs[i] ^ signs[j] == c for i, j, c in constraints)


def test(n, E, weights, stats):
    T0, T1, T2 = [touch(n, E, mode) for mode in [1, 2, 3]]
    sizes = set()
    counts = Counter()
    for mode in product([1, 2], repeat=n):
        parts = classes(4*n, list(E)+states(n, mode))
        if max(parts) == 0:
            sizes.add(mode.count(2))
            counts[sum(w for i, w in zip(mode, weights) if i == 2)] += 1
    orient = compatible(n, E)
    a, b = T0[0]-1, n-T1[0]+1
    assert sizes == set(range(a, b+1, 1+int(orient)))
    assert a == min(sizes) and b == max(sizes)
    lo, hi = mst(T0, weights)[0], sum(weights)-mst(T1, weights)[0]
    assert lo == min(counts) and hi == max(counts)
    prices = sorted(counts)
    assert all(v-u <= sum(sorted(weights)[-2:]) for u, v in zip(prices, prices[1:]))
    height, ways = mst(T2, [w & -w for w in weights])
    coeff = [sum(comb(c, j)*freq for c, freq in counts.items()) % 2
             for j in range(height+1)]
    assert coeff == [0]*height+[ways % 2]
    stats[orient, ways % 2] += 1
    return 2**n


def run():
    rng = Random(20261227)
    for n in [2, 3, 4, 5, 6, 7, 8]:
        stats = Counter()
        total = 0
        if n <= 3:
            models = involutions(tuple(range(4*n)))
        else:
            models = []
            while len(models) < 100:
                slots = list(range(4*n))
                rng.shuffle(slots)
                E = list(zip(slots[::2], slots[1::2]))
                if all(i//4 != j//4 for i, j in E):
                    models.append(E)
        for E in models:
            if max(classes(n, [(a//4, b//4) for a, b in E])):
                continue
            total += test(n, E, [rng.randrange(1, 11) for _ in range(n)], stats)
        print('sites', n, 'carriers by (orientation, minimum-tree parity)',
              sorted(stats.items()), 'assignments', total)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    run()
