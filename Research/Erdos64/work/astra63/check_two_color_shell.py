"""Python 3.10+, supply path to ordinary nauty 2.9.3 geng, max order (15)."""
import sys
from itertools import product, combinations
from subprocess import check_output


def local():
    triples = 0
    for a, b in product(range(1, 4), repeat=2):
        if a+b > 4:
            continue
        for x, y in product(range(-6, 7), repeat=2):
            if len({0, x, y}) < 3:
                continue
            triples += 1
            def forbidden(t, h):
                d = 2 + t - h
                return d < 0 or 0 < d <= 4 or t+2+h in (4, 8, 16)
            assert any(forbidden(t, h) for t, h in
                       [(a, abs(x)), (b, abs(y-x)), (a+b, abs(y))])
    for n in range(6, 4097):
        p = [i for i in range(1, n) if 1 <= abs(n-2*i) <= 4]
        assert len(p) == 4 and max(p)-min(p) <= 4
    print("short triples", triples, "rim orders", 4091)


def adjacency(line):
    n = line[0]-63
    adj = [[] for _ in range(n)]
    i = 0
    for b in range(n):
        for a in range(b):
            if (line[1+i//6]-63) & (32 >> (i % 6)):
                adj[b].append(a)
                adj[a].append(b)
            i += 1
    return adj


def bad_sets(g):
    """Return masks witnessing an X step or a length<=4 path with three Y sites."""
    tips = [i for i, nb in enumerate(g) if len(nb) == 2]
    labels = {v: 1 << i for i, v in enumerate(tips)}
    steps, triples = set(), set()
    for s in tips:
        seen = [0]*len(g)
        stack = [(s, 1 << s, labels[s], 0)]
        while stack:
            v, visited, tag, d = stack.pop()
            if v > s and v in labels:
                if any(seen[v] & (1 << j)
                       for j in range(max(0, d-4), d+5) if j != d):
                    steps.add(labels[s] | labels[v])
                seen[v] |= 1 << d
            if d <= 4 and tag.bit_count() >= 3:
                for t in combinations([labels[w] for w in tips if labels[w] & tag], 3):
                    triples.add(sum(t))
            for w in g[v]:
                if not (1 << w) & visited:
                    stack.append((w, visited | 1 << w, tag | labels.get(w, 0), d+1))
    return len(tips), steps, triples


def main(exe, hi):
    local()
    total_g = total_x = total_a = 0
    for n in range(3, int(hi)+1):
        rows = check_output([exe, "-qCfd2D3", str(n)]).splitlines()
        ng = nx = na = 0
        for row in rows:
            g = adjacency(row)
            if sum(len(nb) == 2 for nb in g) < 2:
                continue
            m, steps, triples = bad_sets(g)
            ng += 1
            full = (1 << m)-1
            for x in range(1, full+1):
                if x.bit_count() < 2:
                    continue
                if any(x & p == p for p in steps):
                    continue
                nx += 1
                for i in range(-1, m):
                    if i >= 0 and x & (1 << i):
                        continue
                    y = full ^ x
                    if i >= 0:
                        y ^= 1 << i
                    na += 1
                    assert any(y & p == p for p in triples), (row, x, y)
        print("order", n, "graphs", ng, "X-no-step", nx, "anchor-tests", na)
        total_g += ng
        total_x += nx
        total_a += na
    print("totals", total_g, total_x, total_a, "survivors", 0)


if __name__ == "__main__":
    main(*sys.argv[1:])
