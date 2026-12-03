"""Read the full physical rails and spokes, and follow cycles directly."""

from collections import Counter


def physical_components(block, copies, hole):
    g = len(block)
    n = copies * g
    red = list(range(n))
    blue = [k * g + value for k in range(copies) for value in block]
    assert all(x % 2 == i % 2 for i, x in enumerate(blue))
    neighbors = [[] for _ in range(2 * n)]

    def join(u, v):
        neighbors[u].append(v)
        neighbors[v].append(u)

    for level, ordering in enumerate((red, blue)):
        k = ordering.index(hole)
        segments = ordering[k + 1 :] + ordering[:k]
        for a, b in zip(segments[::2], segments[1::2]):
            join(level * n + a, level * n + b)
    for v in range(n):
        if v != hole:
            join(v, n + v)

    visited = {hole, n + hole}
    lengths = Counter()
    for start in range(2 * n):
        if start in visited:
            continue
        previous, current, length = None, start, 0
        while current not in visited:
            visited.add(current)
            first, second = neighbors[current]
            nxt = first if first != previous else second
            previous, current = current, nxt
            length += 1
        assert current == start
        lengths[length] += 1
    assert sum(k * count for k, count in lengths.items()) == 2 * n - 2
    return lengths


if __name__ == '__main__':
    eleven = [4, 1, 6, 3, 8, 5, 10, 7, 0, 9, 2]
    thirteen = [2, 7, 12, 1, 4, 11, 6, 9, 0, 5, 8, 3, 10]
    for copies in [3, 5, 7, 9]:
        for hole in range(11 * copies):
            result = physical_components(eleven, copies, hole)
            assert result == {12: copies - 1, 20: (copies + 1) // 2}
        print(f'{11 * copies} sites per rail: all holes give {result}')
    for hole in range(65):
        lengths = physical_components(thirteen, 5, hole)
        assert all(k & (k - 1) for k in lengths)
    print('65 sites per rail: all holes avoid powers in the period-13 example')
