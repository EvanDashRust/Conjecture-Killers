"""Direct physical-graph replay and a numerical check of the price exclusions."""
from collections import deque


def physical_graph(p):
    graph = [[] for _ in range(p)]

    def add(a, b):
        assert a != b and b not in graph[a]
        graph[a].append(b)
        graph[b].append(a)

    for i in range(p - 1):
        add(i, i + 1)
    for i in range(p // 2):
        last = i
        for _ in range(p - 1):
            vertex = len(graph)
            graph.append([])
            add(last, vertex)
            last = vertex
        add(last, p - 1 - i)
    return graph


def direct_census(graph, t):
    # Independent search on raw vertices. A cycle is represented by its
    # least label and the smaller of its two neighbours there placed first.
    cycles = []
    for root in range(len(graph)):
        for first in graph[root]:
            if first <= root:
                continue
            todo = [(first, (1 << root) | (1 << first), 2)]
            while todo:
                last, seen, order = todo.pop()
                for vertex in graph[last]:
                    if vertex == root and order >= 3 and first < last:
                        cycles.append(order)
                    elif vertex > root and not ((seen >> vertex) & 1):
                        todo.append((vertex, seen | (1 << vertex), order + 1))
    terminals = []
    todo = [(0, 1, 0)]
    while todo:
        last, seen, length = todo.pop()
        if last == t:
            terminals.append(length)
            continue
        for vertex in graph[last]:
            if not ((seen >> vertex) & 1):
                todo.append((vertex, seen | (1 << vertex), length + 1))
    bfs = deque([(0, 0)])
    visited = {0}
    while bfs:
        v, dist = bfs.popleft()
        if v == t:
            break
        for w in graph[v]:
            if w not in visited:
                visited.add(w)
                bfs.append((w, dist + 1))
    return sorted(cycles), sorted(terminals), dist


def check_prices(p):
    k = p // 2
    prices = [{1 << j for j in range(1, p.bit_length())
               if p - 1 - 2 * i <= (1 << j) <= 2 * p - 2 - 2 * i}
              for i in range(k)]
    # Constraint propagation uses only the actual two-rung cycle formula.
    while True:
        fixed = [(j, next(iter(menu))) for j, menu in enumerate(prices)
                 if len(menu) == 1]
        changed = False
        for i, menu in enumerate(prices):
            for a in list(menu):
                if any(i != j and (a + b + 2 * abs(i - j)).bit_count() == 1
                       for j, b in fixed):
                    menu.remove(a)
                    changed = True
        if not changed:
            break
    assert all(menu == {p} for menu in prices)
    inner = {a for a in range(2, p + 1) if (a + 1).bit_count() != 1
             and all((a + p + 2 * j).bit_count() != 1 for j in range(1, k))}
    assert not any(a + 1 in inner for a in inner)
    return sorted(inner)


if __name__ == '__main__':
    for p in (4, 8, 16):
        graph = physical_graph(p)
        cycles, paths, dist = direct_census(graph, p - 1)
        assert len(graph) == p * (p + 1) // 2
        assert [len(x) for x in graph[:p]] == [2] + [3] * (p - 2) + [2]
        assert all(len(x) == 2 for x in graph[p:])
        k = p // 2
        expect = [p + p - 1 - 2 * i for i in range(k)]
        expect.extend(2 * p + 2 * (j - i) for i in range(k) for j in range(i + 1, k))
        assert cycles == sorted(expect)
        assert not any(v >= 4 and v.bit_count() == 1 for v in cycles)
        assert paths == sorted([p - 1] + [p + 2 * i for i in range(k)])
        assert dist == p - 1 and max(paths) == 2 * dist
        print(f'p={p} n={len(graph)} d={dist} b={max(paths)} '
              f'cycles={len(cycles)} cycle_lengths={sorted(set(cycles))}')
    for p in (4, 8, 16, 32, 64, 128, 256):
        inner = check_prices(p)
        print(f'p={p} every forced power={p}; permitted central prices={len(inner)}; '
              'adjacent pairs=0')
