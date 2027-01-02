"""Direct tests of triangle trimming, annular parity and restored two-bank corridors."""
from collections import Counter, deque
from itertools import combinations
import random
import networkx as nx

rng = random.Random(844579)
C = Counter()


def erase(seq):
    path = []
    at = {}
    for x in seq:
        if x in at:
            i = at[x]
            for y in path[i+1:]:
                del at[y]
            path = path[:i+1]
        else:
            at[x] = len(path)
            path.append(x)
    return path


def triangles():
    for _ in range(600):
        n = rng.randint(40, 180)
        G = nx.cycle_graph(n)
        for _ in range(rng.randint(0, 7)):
            a, b = rng.sample(range(n), 2)
            G.add_edge(a, b)
        x = 0
        y = n//3
        w = 2*n//3
        P = nx.shortest_path(G, x, y)
        Q = nx.shortest_path(G, x, w)
        R = nx.shortest_path(G, y, w)
        dist, to = nx.multi_source_dijkstra(G, set(Q) | set(R))
        k = max(range(len(P)), key=lambda j: dist[P[j]])
        L = rng.randint(1, 3)
        if dist[P[k]] <= 3 * L:
            continue
        i = max(j for j in range(k) if dist[P[j]] <= L)
        j = min(j for j in range(k+1, len(P)) if dist[P[j]] <= L)
        T = P[i:j+1]
        left = to[T[0]][::-1]
        right = to[T[-1]][::-1]
        u, v = left[-1], right[-1]
        assert not set(left) & set(right)
        assert j-i >= 2 * (dist[P[k]] - L)
        if u in Q and v in Q or u in R and v in R:
            arc = Q if u in Q and v in Q else R
            a, b = arc.index(u), arc.index(v)
            if a > b:
                arc = arc[::-1]
            mid = arc[arc.index(u):arc.index(v)+1]
            C["common side trims"] += 1
        else:
            if u not in Q:
                Q, R = R, Q
            Q = Q[Q.index(u):]
            R = R[R.index(v):]
            all_d = {a: nx.single_source_shortest_path_length(G, a) for a in Q}
            q, t = min(((q, t) for q in Q for t in R
                         if all_d[q][t] <= L),
                        key=lambda pair: Q.index(pair[0]) + R.index(pair[1]))
            A = Q[:Q.index(q)+1]
            B = R[:R.index(t)+1]
            assert all((a, b) == (q, t) or all_d[a][b] > L
                       for a in A for b in B)
            mid = A[:-1] + nx.shortest_path(G, q, t) + B[:-1][::-1]
            C["two-side trims"] += 1
        walk = left[:-1] + mid + right[:-1][::-1]
        returned = erase(walk)
        assert returned[0] == T[0] and returned[-1] == T[-1]
        assert not set(T[1:-1]) & set(returned)
        cycle = T + returned[1:-1][::-1]
        assert nx.is_simple_path(G, cycle) and G.has_edge(cycle[-1], cycle[0])
        C["simple physical returns"] += 1


def odd_length(G, marks):
    best = 10**6
    for start in {x for e in marks for x in e}:
        q = deque([(start, 0)])
        d = {(start, 0): 0}
        while q:
            a, j = q.popleft()
            for b in G[a]:
                bit = j ^ (frozenset((a, b)) in marks)
                if (b, bit) not in d:
                    d[b, bit] = d[a, j] + 1
                    q.append((b, bit))
        best = min(best, d.get((start, 1), 10**6))
    return best


def annuli():
    for _ in range(220):
        n = rng.randrange(27, 120)
        G = nx.cycle_graph(n)
        for _ in range(rng.randrange(7)):
            G.add_edge(*rng.sample(range(n), 2))
        o = rng.randrange(n)
        V, paths = nx.single_source_dijkstra(G, o)
        r = rng.randrange(2, 6)
        j = rng.randrange(3, max(4, max(V.values())))
        F = G.subgraph({v for v in G if V[v] >= j})
        sites = [x for x in F if V[x] == j]
        for x, y in combinations(sites, 2):
            U = nx.single_source_shortest_path_length(G, x)
            if U[y] < 3*r or not nx.has_path(F, x, y):
                continue
            u = paths[x][-1-r]
            band = G.subgraph({v for v in G if r <= U[v] <= 2*r})
            D = nx.node_connected_component(band, u)
            ends = [v for v in D if U[v] == r]
            if any(2*nx.shortest_path_length(G, u, v) >= r for v in ends):
                C["wide local annuli"] += 1
                continue
            marked = {frozenset((a, b)) for a in ends for b in G[a] if U[b] == r-1}
            common = [i for i, (a, b) in enumerate(zip(paths[x], paths[y])) if a == b]
            a = max(common)
            cycle = nx.shortest_path(F, x, y) + paths[y][a:-1][::-1] + paths[x][a+1:-1]
            assert len(set(cycle)) == len(cycle)
            assert sum(frozenset((a, b)) in marked for a, b in
                       zip(cycle, cycle[1:] + cycle[:1])) % 2 == 1
            assert odd_length(G, marked) >= r
            C["nonzero localized parities"] += 1


def transverse():
    for _ in range(100):
        n = rng.randint(90, 190)
        r = rng.randint(2, 5)
        G = nx.Graph()
        nx.add_path(G, range(n+1))
        nx.add_path(G, [0, *range(n+1, 2*n), n])
        for i in rng.sample(range(1, n), rng.randrange(6)):
            G.add_edge(i, n+i)
        i, j = rng.randrange(1, n//6), rng.randrange(5*n//6, n)
        G.add_edge(i, n+i)
        G.add_edge(j, n+j)
        dist = nx.single_source_shortest_path_length(G, 0)
        high = lambda a: nx.node_connected_component(
            G.subgraph({v for v in G if dist[v] >= a}), n)
        M, N = high(i), high(j)
        A = {v for v in M if dist[v] == i}
        B = {v for v in N if dist[v] == j}
        W = M - (A | N)
        assert set(nx.node_boundary(G, W)) <= A | B
        first, second = set(range(i+1, j)), set(range(n+i+1, n+j))
        F = G.subgraph(W).copy()
        F.add_edges_from((-1, x) for x in first)
        F.add_edges_from((-2, x) for x in second)
        S = nx.minimum_node_cut(F, -1, -2)
        assert first | second == W
        assert not any(a in first and b in second or a in second and b in first
                       for a, b in G.subgraph(W-S).edges())
        family = []
        for selected in (first, second):
            active = selected - S
            H = G.subgraph(active | S | A | B)
            d, routes = nx.multi_source_dijkstra(H, A)
            P = routes[min(B, key=d.get)]
            k = len(P) - 1
            assert k >= j - i
            blocked = set(range(4*r+1)) | set(range(k-4*r, k+1))
            if S:
                dt = nx.multi_source_dijkstra_path_length(H, S)
                blocked |= {p for p, a in enumerate(P) if dt[a] <= 3*r}
            charged = 0
            for p in range(0, k-r+1, r):
                if p in blocked or p+r in blocked:
                    continue
                x, y = P[p], P[p+r]
                U = set(nx.single_source_shortest_path_length(G, x, cutoff=r-1))
                V = set(nx.single_source_shortest_path_length(G, y, cutoff=r-1))
                lens = U & V
                assert lens <= active
                assert not lens & set(P[:p+1] + P[p+r:])
                assert all(not lens & old for old in family)
                family.append(lens)
                charged += r
                C["disjoint geodesic interiors"] += 1
            assert k - charged <= 20 * r * (1 + len(S))
            C["separated geodesic sides"] += 1
        C["restored bands"] += 1


if __name__ == "__main__":
    triangles()
    annuli()
    transverse()
    for name in sorted(C):
        print(name, C[name])
    print("All checks passed")
