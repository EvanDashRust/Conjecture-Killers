"""Exhaustive contacts of one cubic unicyclic component off a geodesic."""
from collections import Counter, deque
from itertools import combinations


def distances(adj, root):
    dist = [len(adj) + 1] * len(adj)
    dist[root] = 0
    todo = deque([root])
    while todo:
        u = todo.popleft()
        for v in adj[u]:
            if dist[v] > dist[u] + 1:
                dist[v] = dist[u] + 1
                todo.append(v)
    return dist


def dyadic_closed_by(adj, s, t):
    """Search actual simple paths s to t before adding st."""
    lengths = {d - 1 for d in (4, 8, 16, 32) if d <= len(adj)}
    maximum = max(lengths, default=0)

    def visit(u, used, depth):
        if u == t:
            return depth in lengths
        if depth == maximum:
            return False
        return any(visit(v, used | {v}, depth + 1)
                   for v in adj[u] if v not in used)

    return visit(s, {s}, 0)


def audit(f):
    rows = Counter()
    for holes in range(3):
        span = f - 1 + holes
        if span + 2 * holes > 10:
            continue
        for off_q in range(3 - holes):
            q = f - off_q
            candidates = [(u, v) for u in range(f) for v in range(q, f) if u < v]
            for extra in combinations(candidates, off_q + 1):
                edge_list = [(a, a + 1) for a in range(q - 1)] + list(extra)
                w = [set() for _ in range(f)]
                for u, v in edge_list:
                    w[u].add(v)
                    w[v].add(u)
                ds = [distances(w, u) for u in range(f)]
                if max(ds[0]) > f or ds[0][q - 1] != q - 1:
                    continue
                capacity = [3 - len(vs) for vs in w]
                capacity[0] -= 1
                capacity[q - 1] -= 1
                if min(capacity) < 0:
                    continue
                for interior in combinations(range(1, span), f - 2):
                    tips = [0, span, *interior]
                    graph = [set(vs) for vs in w] + [set() for _ in range(span + 1)]
                    for i in range(span):
                        graph[f + i].add(f + i + 1)
                        graph[f + i + 1].add(f + i)
                    for pos, end in ((0, 0), (span, q - 1)):
                        graph[f + pos].add(end)
                        graph[end].add(f + pos)

                    def assign(owners):
                        k = len(owners)
                        if k == len(tips):
                            rows['geodesic'] += 1
                            # Check each edge in isolation to include all
                            # cycles already in the spine or the component.
                            for ix, nbrs in enumerate(graph):
                                for j in tuple(nbrs):
                                    if ix < j:
                                        graph[ix].remove(j)
                                        graph[j].remove(ix)
                                        bad = dyadic_closed_by(graph, ix, j)
                                        graph[ix].add(j)
                                        graph[j].add(ix)
                                        if bad:
                                            return
                            rows['dyadic_free'] += 1
                            print('witness', span, list(zip(tips, owners)), edge_list)
                            return
                        site = tips[k]
                        for u, rem in enumerate(capacity):
                            if not rem or any(abs(site - tips[i]) > ds[u][v] + 2
                                              for i, v in enumerate(owners)):
                                continue
                            capacity[u] -= 1
                            graph[site + f].add(u)
                            graph[u].add(site + f)
                            assign([*owners, u])
                            graph[site + f].remove(u)
                            graph[u].remove(site + f)
                            capacity[u] += 1

                    assign([0, q - 1])
    return rows['geodesic'], rows['dyadic_free']


if __name__ == '__main__':
    print('feet geodesic_labelled dyadic_free')
    for f in range(3, 12):
        print(f, *audit(f), flush=True)
