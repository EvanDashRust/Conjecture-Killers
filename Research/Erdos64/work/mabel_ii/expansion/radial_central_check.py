"""Finite geometry for the short-ear subgraph and cubic cardinality notes."""
from collections import Counter, defaultdict
from itertools import combinations
import random

import networkx as nx

stats = Counter()
rng = random.Random(832)


def h(k):
    return (-2, 0)[k] if k < 2 else 1 + 3*k//4


def ledger():
    for t in range(301):
        for r in range(int(t > 0), t + 1):
            for f in (0, 1):
                eta = t + r - h(t+f) - 1 + f
                assert eta >= 0
                if not f and not eta:
                    assert t in (2, 3, 4) and r == 1
                assert t + r <= 4*eta + 5
                stats["spare and run inequalities"] += 1
    for W in range(1, 201):
        for Delta in range(W + 1):
            for e in (0, 1):
                # Delta <= W/2 + 4 D0 + 12 + 2e.
                D0 = max(0, (2*Delta-W-24-4*e+7)//8)
                assert 8*(2*W-D0+Delta+2+2*e) <= 23*W+40+20*e
                stats["tail minimizations"] += 1


def hydro(G, Q, Y, W, a):
    P = len(Q)-1
    K = sorted({len(p)-1 for p in nx.all_simple_paths(Y, Q[0], Q[-1])})
    assert min(K) >= P-W and max(K) == P
    for trial in nx.all_simple_paths(Y, Q[0], Q[-1]):
        parts = []
        last = 0
        for j in range(1, len(trial)):
            if trial[j] not in Q:
                continue
            arc = trial[last:j+1]
            span = abs(Q.index(arc[0])-Q.index(arc[-1]))
            if len(arc) != 2 or span != 1:
                parts.append((arc, span-len(arc)+1))
            last = j
        F = nx.Graph()
        nx.add_path(F, Q)
        old = P
        rng.shuffle(parts)
        for p, saving in parts:
            assert not set(p[1:-1]) & set(F)
            assert 0 <= saving <= W
            nx.add_path(F, p)
            new = nx.shortest_path_length(F, Q[0], Q[-1])
            assert old - saving <= new <= old and new >= P-W > a
            old = new
            stats["one-ear additions"] += 1
        stats["whole retained paths"] += 1


def trim(Q, Y):
    A = [i for i, v in enumerate(Q)
         if Y.degree(v) > (1 if i in (0, len(Q)-1) else 2)]
    if not A:
        return
    x, y = Q[A[0]], Q[A[-1]]
    F = Y.subgraph(set(Y) - set(Q[:A[0]]) - set(Q[A[-1]+1:])).copy()
    assert nx.is_connected(F)
    long = [(a, b) for a, b in zip(A, A[1:]) if b-a >= 4]
    rng.shuffle(long)
    required = []
    for a, b in long:
        segment = Q[a:b+1]
        if not set(segment).issubset(F):
            assert not set(segment).intersection(F)
            continue
        W = F.subgraph(set(F)-set(segment[1:-1]))
        if nx.has_path(W, x, y):
            F = W.subgraph(nx.node_connected_component(W, x)).copy()
            stats["optional long segments"] += 1
        else:
            required.append(segment)
            stats["compulsory long segments"] += 1
    for segment in required:
        bridges = set(map(frozenset, nx.bridges(F)))
        assert all(frozenset(e) in bridges for e in zip(segment, segment[1:]))
        for path in nx.all_simple_paths(F, x, y):
            assert set(segment) <= set(path)


def groups(records, K):
    buckets = defaultdict(list)
    for i, j, p in records:
        buckets[j-i-p].append((i, j, p))
    for d, vals in buckets.items():
        vals.sort()
        assert d in K and d > 0
        for (i,j,_), (u,v,_) in zip(vals, vals[1:]):
            assert i < u and j < v
        groups = []
        while vals:
            i, j, p = vals[0]
            take = [w for w in vals if w[0] <= j]
            vals = vals[len(take):]
            gains = {0, d}
            gains.update(2*d-2*(j-u) for u,v,p0 in take[1:])
            assert gains <= K and 3*(len(gains)-1) >= len(take)
            groups.append((i, take[-1][1], len(take), gains))
            stats["ordered interval groups"] += 1
            stats["nontrivial interval groups"] += len(take) > 1
        for parity in (0, 1):
            end, cnt, gains = -1, 0, {0}
            for i, j, t, menu in groups[parity::2]:
                assert i > end
                end, cnt = j, cnt+t
                gains = {x+y for x in gains for y in menu}
            assert gains <= K and cnt <= 3*(len(K)-1)


def inspect(G, Q):
    s, t = Q[0], Q[-1]
    P = len(Q)-1
    K = {P+1-len(p) for p in nx.all_simple_paths(G, s, t)}
    if min(K) < 0:
        return
    coords = {v: i for i,v in enumerate(Q)}
    Z = []
    for W in nx.connected_components(G.subgraph(set(G)-set(Q))):
        B = sorted(nx.node_boundary(G, W), key=coords.get)
        assert len(B) >= 2
        T = nx.minimum_spanning_tree(G.subgraph(W))
        for v in B:
            T.add_edge(v, min(set(G[v]) & W))
        costs = [coords[v]-coords[B[0]]-nx.shortest_path_length(T, B[0], v)
                 for v in B[1:]]
        assert all(x in K for x in costs)
        assert all(x + 2 <= y for x, y in zip(costs, costs[1:]))
        assert len(B) <= len(K)+1
        stats["tree contact sets"] += 1
        stats["at least four contacts"] += len(B) >= 4
        J = G.subgraph(set(W) | set(B)).copy()
        J.remove_edges_from(G.subgraph(B).edges())
        ears = []
        for i, j in combinations(B, 2):
            for path in nx.all_simple_paths(J, i, j):
                if not set(path[1:-1]) <= W:
                    continue
                d = coords[j]-coords[i]-len(path)+1
                assert d in K
                ears.append((coords[i], coords[j], d, path))
        Z.append((J, ears, set(coords[u] for u in B)))
    chords = [(i, j, 1) for i, j in combinations(range(P+1), 2)
              if j > i+1 and G.has_edge(Q[i],Q[j])]
    groups(chords, K)
    stats["longest Q"] += 1
    gains = sorted(K)
    for W, H in zip(gains, gains[1:]):
        if H <= 2*W:
            continue
        a = P-H
        Y = nx.Graph()
        nx.add_path(Y, Q)
        for i, j, p in chords:
            if j-i-p <= W:
                Y.add_edge(Q[i], Q[j])
        bad = []
        for J, ears, B in Z:
            if max(d for i,j,d,p in ears) <= W:
                Y.add_edges_from(J.edges())
            else:
                bad.append((J, ears, B))
        hydro(G, Q, Y, W, a)
        trim(Q, Y)
        stats["tested gaps"] += 1
        crossing = {i for J, L, B in bad for u,v,d,path in L if d >= H for i in (u,v)}
        silent = set().union(*(B for J,L,B in bad)) - crossing
        for J, L, B in bad:
            for u,v,d,path in L:
                if d >= H:
                    for x in B & silent:
                        assert u < x < v and 2*min(x-u,v-x) >= H-W
                        stats["silent contacts"] += 1
        for x, y in combinations(sorted(silent), 2):
            assert y-x <= W or 2*(y-x) >= H-W
        assert len(silent) <= (W+1)*(1+2*P//(H-W))
        if P < 2*a:
            continue
        X = sorted(set(range(a, H+1)).intersection(set().union(*(B for J,L,B in bad))))
        assert not X or X[-1]-X[0] <= W
        left = {}
        right = {}
        for y in X:
            left[y] = max(d for J,L,B in bad for i,j,d,p in L if j == y and i < a)
            right[y] = max(d for J,L,B in bad for i,j,d,p in L if i == y and j > H)
            assert max(left[y], right[y]) <= W
        for x, y in combinations(X, 2):
            assert left[y] + right[x] >= 2*(y-x)
            assert x-nx.shortest_path_length(Y,s,Q[x]) + right[x] <= W
            assert P-y-nx.shortest_path_length(Y,Q[y],t) + left[y] <= W
            stats["paired crossing arms"] += 1


def marker_check(records, K, P):
    if not records:
        return
    counts = Counter()
    for rev in (0, 1):
        nodes = defaultdict(lambda: defaultdict(list))
        for name, x, b, y, A, B in records:
            if (A <= B) != (not rev):
                continue
            if rev:
                x, b, y, A, B = P-y, P-b, P-x, B, A
            assert 0 < A <= B
            lo, hi, depth = 0, P, 0
            while True:
                mid = (lo+hi)//2
                if x <= mid < b:
                    break
                if b <= mid:
                    hi = mid
                else:
                    lo = mid+1
                depth += 1
            nodes[(depth, lo)][A].append((b, y, B, name))
        levels = defaultdict(lambda: {0})
        seen = defaultdict(set)
        for (depth, lo), Ds in nodes.items():
            names = {g[3] for rec in Ds.values() for g in rec}
            assert seen[depth].isdisjoint(names)
            seen[depth].update(names)
            levels[depth] = {a+b for a in levels[depth] for b in (set(Ds) | {0})}
            assert levels[depth] <= K
            for d, rec in Ds.items():
                assert len(set(g[3] for g in rec)) == len(rec)
                groups = []
                rec = sorted(rec)
                while rec:
                    b, y, B, name = rec[0]
                    selected = [u for u in rec if u[0] < y]
                    groups.append(selected)
                    rec = rec[len(selected):]
                beta = 0
                hist = Counter()
                ranges = []
                for items in reversed(groups):
                    b, y, B, name = items[0]
                    assert beta in K
                    ranges.append((beta, beta+B+d))
                    for c, _, _, _ in items[1:]:
                        gain = beta + d+B-2*(c-b)
                        assert gain in K and beta <= gain < beta+B+d
                        hist[gain] += 1
                        stats["mixed tripod reversals"] += 1
                    beta += B
                    stats["tripod pivots"] += 1
                assert beta in K
                assert all(x[1] <= y[0] for x, y in zip(ranges, ranges[2:]))
                assert max(hist.values(), default=0) <= 2
                counts[depth] += sum(map(len, groups))
    assert sum(counts.values()) == len(records)


def tripod_fixture(n, mirror):
    d = 10*n
    P = 3*d + 5
    G = nx.path_graph(P+1)
    records = []
    for i in range(n):
        b = d + 10*i + 3
        x, y = b-d-3, b+d+3
        u, v, w = 4*d+3*i, 4*d+3*i+1, 4*d+3*i+2
        G.add_edges_from([(x,u),(x+2,u),(u,v),(v,b),(v,w),(w,y),(w,y-2)])
        records.append((i, x, b, y, d, d))
    K = {P+1-len(path) for path in nx.all_simple_paths(G, 0, P)}
    assert min(K) == 0
    if mirror:
        records = [(i, P-y, P-b, P-x, B, A) for i,x,b,y,A,B in records]
    marker_check(records, K, P)


def connected_fixtures():
    for n in range(9, 25):
        for _ in range(8):
            G = nx.path_graph(n)
            G.add_edge(0, n-1)
            for j in range(4):
                i, k = sorted(rng.sample(range(n), 2))
                if k-i < 2:
                    continue
                if j == 0:
                    G.add_edge(i, k)
                    continue
                start = max(G)+1
                t = rng.randrange(1, min(k-i, 4))
                nx.add_path(G, [i, *range(start, start+t), k])
            inspect(G, list(range(n)))
    for k in range(1, 9):
        P = 8*k + 4
        G = nx.path_graph(P+1)
        u, v = P//2 - k, P//2 + k
        x, y = P+1, P+u-1
        G.add_edges_from([(0,x), (x,P), (y,u), (y,v)])
        nx.add_path(G, range(x, y+1))
        inspect(G, list(range(P+1)))
    for k in range(3, 8):
        G = nx.path_graph(5*k+1)
        G.add_edge(0, 5*k)
        for i in range(k):
            G.add_edge(5*i+1, 5*i+3)
        inspect(G, list(range(5*k+1)))


if __name__ == "__main__":
    ledger()
    for G in nx.graph_atlas_g():
        if 3 <= len(G) <= 7 and nx.is_biconnected(G) and G.size() <= 9:
            for s, t in combinations(G, 2):
                Q = max(nx.all_simple_paths(G, s, t), key=len)
                inspect(G, Q)
    connected_fixtures()
    for n in (2, 3):
        for mirror in (False, True):
            tripod_fixture(n, mirror)
    print("2-connected atlas through seven sites and nine edges, plus synthetic graphs")
    for name in sorted(stats):
        print(name, stats[name])
    print("All checks passed")
