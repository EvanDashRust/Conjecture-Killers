"""Exact bounded chart for the two protected near-power paths.

Each bead is a literal hexagon.  Simple terminal routes must use every
join and independently choose either arc in each bead.  The recursion
keeps multiplicities by length, so remains small at large D.  At D=16
an additional edge-level DFS enumerates the physical paths and cycles.
"""
from collections import Counter


def arc_counts(power):
    k = power // 4 - 1
    counts = Counter({4 + k - 1: 1})
    for index in range(k):
        alternatives = (2, 4) if index == 0 else (3, 3)
        new = Counter()
        for old, multiplicity in counts.items():
            for length in alternatives:
                new[old + length] += multiplicity
        counts = new
    return counts


def check_physical_chart(power):
    k = power // 4 - 1
    n = 6 * k + 6
    g = [set() for _ in range(n)]

    def edge(a, b):
        g[a].add(b)
        g[b].add(a)

    exits = []
    for i in range(k):
        base = 6 * i
        for j in range(6):
            edge(base + j, base + (j + 1) % 6)
        exits.append(base + (2 if i == 0 else 3))
        if i:
            edge(exits[i - 1], base)
    x1, y1, x2, y0, x0, y2 = range(6 * k, n)
    for a, b in [(x1, y1), (y1, 0), (exits[-1], y0), (y0, x2), (x0, y2)]:
        edge(a, b)
    count = Counter()

    def path(v, seen):
        if v == x2:
            count[len(seen) - 1] += 1
            return
        for w in g[v] - seen:
            path(w, seen | {w})

    path(x1, {x1})
    assert count == arc_counts(power)
    edge(x1, x2)
    edge(y1, y2)
    lengths = Counter()

    def cycle(start, sequence, seen):
        last = sequence[-1]
        if len(sequence) >= 3 and start in g[last] and sequence[1] < last:
            lengths[len(sequence)] += 1
        for w in g[last] - seen:
            if w > start:
                cycle(start, sequence + [w], seen | {w})

    for start in range(n):
        cycle(start, [start], {start})
    assert lengths == Counter({6: k}) + Counter({d + 1: q for d, q in count.items()})
    return count, lengths


if __name__ == '__main__':
    for power in (16, 32, 64):
        result = arc_counts(power)
        assert sorted(result) == [power - 2, power]
        print(power, sorted(result.items()))
    paths, cycles = check_physical_chart(16)
    print('physical DFS at 16, terminal paths', dict(paths), 'cycles', dict(cycles))
