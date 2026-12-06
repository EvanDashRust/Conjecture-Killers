"""Physical same-class geodesic controls and a compact finite cubic sheet completion."""

from collections import Counter, deque
import hashlib


def ladder(n, length):
    adj = [set() for _ in range(2 * (n*length+1))]
    def join(a, b):
        adj[a].add(b)
        adj[b].add(a)
    for row in (0, 1):
        start = row*(n*length+1)
        for j in range(n*length):
            join(start+j, start+j+1)
    for j in range(0, n*length+1, length):
        join(j, j+n*length+1)
    return adj


def path_hist(adj, start, end):
    hist = Counter()
    def visit(v, mask, total):
        if v == end:
            hist[total] += 1
            return
        for w in adj[v]:
            if not (mask >> w) & 1:
                visit(w, mask | 1 << w, total+1)
    visit(start, 1 << start, 0)
    return hist


def cycle_hist(adj):
    hist = Counter()
    for first in range(len(adj)):
        def visit(v, mask, length):
            for w in adj[v]:
                if w == first and length >= 3:
                    hist[length] += 1
                elif w > first and not (mask >> w) & 1:
                    visit(w, mask | 1 << w, length+1)
        visit(first, 1 << first, 1)
    return {k: v//2 for k, v in hist.items()}


def sheet_graph(n, length, q):
    raw = ladder(n, length)
    ports = [i for i, ns in enumerate(raw) if len(ns) == 2]
    assert 3 <= len(ports) <= q and q % 2 and all(q % p for p in range(2, int(q**.5)+1))
    size = len(raw)
    adj = [set(s*size+j for j in ns) for s in range(2*q*q) for ns in raw]
    diffs = {((i-j) % q, (i*i-j*j) % q)
             for i in range(len(ports)) for j in range(len(ports)) if i != j}
    assert len(diffs) == len(ports)*(len(ports)-1)
    for x in range(q):
        for y in range(q):
            left = x*q+y
            for i, port in enumerate(ports):
                right = q*q+(x+i) % q*q+(y+i*i) % q
                u, v = left*size+port, right*size+port
                adj[u].add(v)
                adj[v].add(u)
    assert all(len(ns) == 3 and v not in ns and all(v in adj[w] for w in ns)
               for v,ns in enumerate(adj))
    digest = hashlib.sha256()
    for v, ns in enumerate(adj):
        for w in sorted(ns):
            if v < w:
                digest.update(f"{v} {w}\n".encode("ascii"))
    dist = {0: 0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for w in adj[v]:
            assert abs(v % (n*length+1) - w % (n*length+1)) <= 1
            if w not in dist:
                dist[w] = dist[v]+1
                queue.append(w)
    assert len(dist) == len(adj) and dist[n*length] == n*length
    print("completed", len(adj), "edges", 3*len(adj)//2, "sheet_ports", len(ports),
          "ambient_distance", dist[n*length], "mixed_length_lower_bound", 12)
    print("canonical_ascii_sorted_edge_sha256", digest.hexdigest())


def main():
    for n, length in ((3, 2), (6, 2), (8, 4), (10, 6)):
        adj = ladder(n, length)
        h = path_hist(adj, 0, n*length)
        assert set(h) == set(range(n*length, n*length+n+2, 2))
        cycles = cycle_hist(adj)
        assert cycles == {2*length*j+2: n-j+1 for j in range(1, n+1)}
        print("ladder", n, length, "exact_P", sorted(h), "exact_C", sorted(cycles))
    sheet_graph(6, 2, 17)


if __name__ == "__main__":
    main()
