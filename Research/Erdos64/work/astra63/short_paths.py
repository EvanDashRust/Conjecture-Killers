"""Saturate a longest path in a graph whose terminal-edge completion is
3-connected.  See short_paths.md.  Lengths count physical edges."""
from collections import Counter
from itertools import combinations
import sys


def lengths(lines, start, end):
    neighbors = {}
    for line in lines:
        for x, y in zip(line, line[1:]):
            neighbors.setdefault(x, set()).add(y)
            neighbors.setdefault(y, set()).add(x)

    def walk(x, used):
        if x == end:
            yield len(used) - 1
            return
        for y in neighbors[x] - used:
            yield from walk(y, used | {y})

    return set(walk(start, {start}))


def allowed(lines, ear, b):
    if any(x + len(ear) - 1 in (4, 8) for x in lengths(lines, ear[0], ear[-1])):
        return False
    terminal = lengths(lines + [ear], 0, b)
    return min(terminal) >= 2 and max(terminal) <= b


def extensions(lines, u, n, b):
    others = [v for v in range(n) if v != u]
    for v in others:
        if 1 not in lengths(lines, u, v) and allowed(lines, [u, v], b):
            yield lines + [[u, v]], n
    for v, w in combinations(others, 2):
        for first in range(2, b + 1):
            mid = n + first - 1
            p = [u, *range(n, mid), v]
            if not allowed(lines, p, b):
                continue
            for z in p[1:-1]:
                for last in range(1, b):
                    top = mid + last - 1
                    q = [z, *range(mid, top), w]
                    if allowed(lines + [p], q, b):
                        yield lines + [p, q], top


def check(b):
    hist = Counter()

    def search(lines, n, depth):
        hist[depth] += 1
        deg = [0] * n
        for p in lines:
            for x, y in zip(p, p[1:]):
                deg[x] += 1
                deg[y] += 1
        need = [u for u in range(n) if deg[u] < (2 if u in (0, b) else 3)]
        if not need:
            raise RuntimeError(('survivor', lines))
        # Prefer the middle of the original path.
        u = max(need, key=lambda i: max(0, min(i, b-i)))
        for nxt, size in extensions(lines, u, n, b):
            search(nxt, size, depth + 1)

    search([list(range(b + 1))], b + 1, 0)
    print('b', b, 'states', sum(hist.values()), 'depths', dict(sorted(hist.items())), flush=True)


if __name__ == '__main__':
    for b in (map(int, sys.argv[1:]) if sys.argv[1:] else range(2, 9)):
        check(b)
