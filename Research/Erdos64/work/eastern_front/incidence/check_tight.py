"""Local exception for the 58/31 argument. Exhaustive over owner masks.

The direct R-to-R route on sites 1..7 already costs one unit. This checks
that a presumed tight word permits a weight-two label (or more).
"""
from itertools import combinations


def independent_count(s, predicate):
    """Greedy packing of equal-length intervals."""
    total = start = 0
    for k in range(len(s) - 2):
        if k >= start and predicate(s[k], s[k + 2]):
            total += 1
            start = k + 3
    return total


def legs(s):
    return independent_count(s, lambda a, b: 'X' not in (a, b) and (a in 'DO' or b in 'DO'))


def legal_words(n):
    def extend(s):
        i = len(s)
        if i == n:
            yield s
            return
        if i in (second, 2):
            yield from extend(s + 'X')
            return
        yield from extend(s + 'R')
        if all(i < k or s[i-k] not in 'DO' for k in (2, 6, 14)):
            yield from extend(s + 'O')

    for second in (1, 3):
        yield from extend('D')


def possible_routes(s):
    # 0 denotes the owner, other vertices are site numbers.
    graph = {i: [] for i in range(len(s) + 1)}

    def edge(a, b):
        graph[a].append(b)
        graph[b].append(a)

    for i, letter in enumerate(s, 1):
        if i > 1:
            edge(i - 1, i)
        if letter in 'DO':
            edge(0, i)

    def extend(path):
        if len(path) == 7:
            if path[-1] and s[path[-1]-1] in 'DR':
                yield path
            return
        for i in graph[path[-1]]:
            if i not in path:
                yield from extend(path + (i,))

    routes = {}
    for i, letter in enumerate(s, 1):
        if letter in 'DR':
            for path in extend((i,)):
                routes.setdefault((i, path[-1]), path)
    return graph, routes


def witness_triangle(s):
    graph, routes = possible_routes(s)
    for u, v, w in combinations(range(1, len(s) + 1), 3):
        pairs = ((u, v), (u, w), (v, w))
        if not all(pair in routes for pair in pairs):
            continue
        paths = [routes[pair] for pair in pairs]
        for (a, b), path in zip(pairs, paths):
            assert s[a-1] in 'DR' and s[b-1] in 'DR'
            assert (path[0], path[-1]) == (a, b)
            assert len(path) == len(set(path)) == 7
            assert all(j in graph[i] for i, j in zip(path, path[1:]))
        return (u, v, w), paths
    raise AssertionError(s)


def main():
    for n in [11, 14, 17, 20]:
        counts = [0] * 5
        for s in legal_words(n):
            counts[0] += 1
            if legs(s) != 2:
                continue
            counts[1] += 1
            if independent_count(s, lambda a, b: a in 'DR' and b in 'DR') > n // 3 - 3:
                continue
            counts[2] += 1
            if legs(s[7:]) >= 2 or any(a == b == 'R' for a, b in zip(s[7:], s[13:])):
                continue
            counts[3] += 1
            triple, paths = witness_triangle(s)
            print(s, triple, ' '.join('-'.join(map(str, route)) for route in paths))
            counts[4] += 1
        print('order', n, 'counts', *counts)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    main()
