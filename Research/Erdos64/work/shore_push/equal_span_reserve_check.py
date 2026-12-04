"""Independently enumerate the paired-shore example after suppressing bivalents."""

from collections import Counter, defaultdict


class Graph:
    def __init__(self):
        self.adj = []

    def site(self):
        self.adj.append(set())
        return len(self.adj) - 1

    def path(self, start, stop, length):
        assert start != stop and length > 0
        u = start
        for i in range(length):
            v = stop if i + 1 == length else self.site()
            assert v not in self.adj[u]
            self.adj[u].add(v)
            self.adj[v].add(u)
            u = v


def shore(graph, M, r, p, low, high):
    start = graph.site()
    hub = graph.site()
    end = start
    graph.path(end, hub, r)
    for _ in range(low // p - 1):
        nxt = graph.site()
        graph.path(end, nxt, p)
        graph.path(nxt, hub, r)
        end = nxt
    nxt = graph.site()
    graph.path(end, nxt, p - 2 * M - 2)
    end, nxt = nxt, graph.site()
    graph.path(end, nxt, 2)
    graph.path(end, nxt, 2 + high - low)
    end = nxt
    for _ in range(M):
        nxt = graph.site()
        graph.path(end, nxt, 1)
        graph.path(end, nxt, 2)
        end = nxt
    return start, end


def suppress(graph, marked):
    keep = {i for i, ns in enumerate(graph.adj) if len(ns) != 2} | set(marked)
    adj = defaultdict(list)
    seen = set()
    for u in sorted(keep):
        for v in graph.adj[u]:
            edge = tuple(sorted((u, v)))
            if edge in seen:
                continue
            tag = len(seen)
            seen.add(edge)
            prev, cur, length = u, v, 1
            while cur not in keep:
                nxt, = graph.adj[cur] - {prev}
                seen.add(tuple(sorted((cur, nxt))))
                prev, cur, length = cur, nxt, length + 1
            adj[u].append((cur, length, tag))
            if cur != u:
                adj[cur].append((u, length, tag))
    assert len(seen) == sum(map(len, graph.adj)) // 2
    return adj


def terminal_lengths(adj, start, end):
    lengths = set()
    queue = [(start, {start}, 0)]
    while queue:
        v, used, distance = queue.pop()
        if v == end:
            lengths.add(distance)
            continue
        for w, cost, _ in adj[v]:
            if w not in used:
                queue.append((w, used | {w}, distance + cost))
    return lengths


def cycles(adj):
    counts = Counter()
    for start in adj:
        for v, first_cost, first_tag in adj[start]:
            if v == start:
                counts[first_cost] += 1
                continue
            if v < start:
                continue
            queue = [(v, {start, v}, first_cost)]
            while queue:
                u, used, distance = queue.pop()
                for w, cost, tag in adj[u]:
                    if w == start and first_tag < tag:
                        counts[distance + cost] += 1
                    elif w > start and w not in used:
                        queue.append((w, used | {w}, distance + cost))
    return counts


def expected(M, r, p, low, high):
    star = {low - p} | {p * i + 2 * r for i in range(low // p - 1)}
    return {a + p - M + j + extra for a in star for j in range(M + 1)
            for extra in (0, high - low)}


def main():
    M, r, p, D = 2, 4, 32, 128
    g = Graph()
    P = shore(g, M, r, p, D, 5 * D // 2)
    Q = shore(g, M, r, p, 2 * D, 5 * D // 2)
    before = suppress(g, P + Q)
    for terminals, low in ((P, D), (Q, 2 * D)):
        actual = terminal_lengths(before, *terminals)
        assert actual == expected(M, r, p, low, 5 * D // 2)
        assert max(actual) == 5 * D // 2
        assert all(low - j in actual for j in range(M + 1))
        print(f"low={low} spectrum_size={len(actual)} longest={max(actual)}")
    for u, v in zip(P, Q):
        g.path(u, v, 1)
    counts = cycles(suppress(g, ()))
    dyadics = [k for k in counts if k >= 4 and k & (k - 1) == 0]
    assert not dyadics
    print(f"order={len(g.adj)} edges={sum(map(len, g.adj)) // 2} "
          f"degrees={dict(sorted(Counter(map(len, g.adj)).items()))}")
    print(f"cycles={sum(counts.values())} distinct_lengths={len(counts)} "
          f"dyadics={dyadics}")


if __name__ == "__main__":
    main()
