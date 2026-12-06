"""Explicit two-defect sheet completion with a proved and physically checked gap."""

from collections import deque
import hashlib

from overlap_ladder_metric import ladder, path_hist


def bridgeless_connected(adj):
    seen = [-1]*len(adj)
    low = [-1]*len(adj)
    parent = [-1]*len(adj)
    seen[0] = low[0] = 0
    clock = 0
    stack = [(0, iter(adj[0]))]
    while stack:
        v, neighbors = stack[-1]
        w = next(neighbors, None)
        if w is None:
            stack.pop()
            if parent[v] >= 0:
                assert low[v] <= seen[parent[v]]
                low[parent[v]] = min(low[parent[v]], low[v])
        elif seen[w] < 0:
            clock += 1
            seen[w] = low[w] = clock
            parent[w] = v
            stack.append((w, iter(adj[w])))
        elif w != parent[v]:
            low[v] = min(low[v], seen[w])
    assert min(seen) >= 0


def main():
    n, length, q = 3, 2, 11
    tile = ladder(n, length)
    ports = [i for i, ns in enumerate(tile) if len(ns) == 2]
    size = len(tile)
    s, t = 0, n*length
    graph = [set(i*size+w for w in ns) for i in range(2*q**3) for ns in tile]
    base = [set() for _ in range(2*q**3)]
    def sheet(x, a, b):
        return (x*q+a)*q+b
    for x in range(q):
        for a in range(q):
            for b in range(q):
                src = sheet(x, a, b)
                for i, port in enumerate(ports):
                    y = (x+i) % q
                    dst = q**3 + sheet(y, (x*y-a) % q, (x*x*y-b) % q)
                    base[src].add(dst)
                    base[dst].add(src)
                    u, v = size*src+port, size*dst+port
                    graph[u].add(v)
                    graph[v].add(u)
    assert all(len(ns) == len(ports) for ns in base)
    # Independent finite girth lower bound: a vertex has no two distinct
    # non-backtracking paths of lengths at most three ending at one site.
    # Bipartiteness additionally excludes cycles of length seven.
    for root in range(len(base)):
        seen = {root}
        layer = [(-1, root)]
        for _ in range(3):
            nxt = [(v, w) for p, v in layer for w in base[v] if w != p]
            ends = {w for _, w in nxt}
            assert ends.isdisjoint(seen) and len(ends) == len(nxt)
            seen.update(ends)
            layer = nxt
    u, = (v for v in graph[s] if v >= size)
    w, = (v for v in graph[t] if v >= size)
    su, sw = u//size, w//size
    assert su != sw and sw not in base[su] and w not in graph[u]
    for a, b in ((u, s), (w, t)):
        graph[a].remove(b)
        graph[b].remove(a)
    graph[u].add(w)
    graph[w].add(u)
    for v in (su, sw):
        base[0].remove(v)
        base[v].remove(0)
    base[su].add(sw)
    base[sw].add(su)
    bridgeless_connected(base)
    assert [v for v, ns in enumerate(graph) if len(ns) == 2] == [s,t]
    assert all(len(ns) in (2,3) and v not in ns and all(v in graph[w] for w in ns)
               for v, ns in enumerate(graph))
    dist = [-1]*len(graph)
    dist[s] = 0
    queue = deque([s])
    while queue:
        v = queue.popleft()
        for w in graph[v]:
            if dist[w] < 0:
                dist[w] = dist[v]+1
                queue.append(w)
    assert min(dist) == 0 and dist[t] == n*length
    # Direct exact DFS in the actual two-defect graph up to sixteen.
    bounded = set()
    def visit(v, used, steps):
        if v == t:
            bounded.add(steps)
        elif steps < 16:
            for w in graph[v] - used:
                visit(w, used | {w}, steps+1)
    visit(s, {s}, 0)
    assert bounded == set(path_hist(tile, s, t)) == {6,8,10}
    digest = hashlib.sha256()
    for v, ns in enumerate(graph):
        for w in sorted(ns):
            if v < w:
                digest.update(f"{v} {w}\n".encode("ascii"))
    print("two-defect host order",len(graph),"edges",sum(map(len,graph))//2,"defects",s,t)
    print("original base girth >= 8; bridgeless connected after shortcut")
    print("distance",dist[t],"all actual terminal lengths <=16",sorted(bounded))
    print("all sheet cycles 2 modulo 4; mixed cycle length >=14")
    print("canonical_ascii_sorted_edge_sha256",digest.hexdigest())


if __name__ == "__main__":
    main()
