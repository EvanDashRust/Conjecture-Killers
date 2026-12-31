"""Contact, order, cut-cover and rank controls for many_prescriptions. NetworkX."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(650368)
C = Counter()


def reroute(n, gaps, jumps, protected):
    G = nx.cycle_graph(n)
    saved = sum(b - a for a, b in gaps) - len(jumps)
    assert saved > 0
    for a, b in gaps:
        assert a < b and not protected.intersection(range(a, b + 1))
        G.remove_edges_from((i, i + 1) for i in range(a, b))
        G.remove_nodes_from(range(a + 1, b))
    G.add_edges_from(jumps)
    assert len(G) == n - saved
    assert protected <= set(G) and nx.is_connected(G)
    assert all(d == 2 for v, d in G.degree())
    C["edits_" + str(len(jumps))] += 1


def check_order():
    # Large coordinate gaps, all prices one. Ties in either bin allowed.
    # Test the actual two and four rung savings before using the channels.
    n = 1100
    bins = [list(range(1, 301)), list(range(361, 661)), list(range(721, 1021))]
    protected = set(range(n)) - set(sum(bins, []))
    for _ in range(1400):
        H = set()
        links, cells, witnesses = {}, {}, {}
        for j in (1, 2):
            I = sorted(rng.choices(bins[0], k=rng.randrange(1, 10)))
            J = sorted(rng.choices(bins[j], k=len(I)), reverse=True)
            if rng.randrange(7) == 0:
                J = [J[0]] * len(I)
            if rng.randrange(6) == 0:
                J.reverse()
            links[j] = A = sorted(set(zip(I, J)))
            W = [(u, v) for u, v in combinations(A, 2)
                 if v[0] - u[0] > 20 and u[1] != v[1]]
            witnesses[j] = W

            def cover(B):
                if not B:
                    return
                if B[-1][0] - B[0][0] > 40:
                    assert len(set(y for x, y in B)) == 1
                    H.add(B[0][1])
                    C["single_receiver"] += 1
                else:
                    H.update(x for x, y in B)

            if not W:
                cover(A)
                cells[j] = set()
                continue
            l = min(v[0] for u, v in W)
            h = max(u[0] for u, v in W)
            cover([a for a in A if a[0] < l])
            cover([a for a in A if a[0] > h])
            H.update(x for x in bins[0] if min(abs(x-l), abs(x-h)) <= 50)
            cells[j] = set(range(l + 51, h - 50))
        for j in (1, 2):
            for x, y in links[j]:
                assert x in cells[j] or x in H or y in H
                C["covered_links"] += 1
        cross = cells[1] & cells[2]
        if not cross:
            C["disjoint_cells"] += 1
            continue
        z = min(cross)
        A = next(w for w in witnesses[1] if w[1][0] < z-50)
        B = next(w for w in witnesses[2] if w[0][0] > z+50)
        both = A + B
        bad = [w for w in (A, B) if w[0][1] < w[1][1]]
        if bad:
            jump = bad[0]
            reroute(n, list(zip(*jump)), jump, protected)
        else:
            gaps = [tuple(sorted(p)) for w in (A, B) for p in zip(*w)]
            reroute(n, gaps, both, protected)


def check_cut():
    # Check a cut in a real ring with off-ring paths and arbitrary star tips.
    n, r = 96, 5
    P = set(range(n))
    X = list(range(5, 38))
    Y = list(range(85, 52, -1))
    U = set(X+Y)
    for rep in range(340):
        H = set(rng.sample(sorted(P-U), 3)) | set(rng.sample(X+Y, 5))
        G = nx.cycle_graph(n)

        def path(x, y, l):
            nx.add_path(G, [x, *range(len(G), len(G)+l-1), y])

        # Internally private rungs. Random choice of a disjoint subfamily.
        a = rng.randint(1, 25)
        I = sorted(rng.sample(range(len(X)), a))
        J = sorted(rng.sample(range(len(Y)), a))
        for i, j in zip(I, J):
            path(X[i], Y[j], rng.randint(1, 3))
        for _ in range(20):
            path(rng.choice(X+Y), rng.choice(sorted(H-U)), rng.randint(1, 2*r))
        for _ in range(9):
            path(rng.choice(X+Y), rng.choice(sorted(P-U)), rng.randint(r+1, 3*r))
        for rail in (X, Y):
            for _ in range(7):
                i = rng.randrange(len(rail)-3)
                path(rail[i], rail[i+2], 2)

        safe = set(X[r+1:-r-1]+Y[r+1:-r-1])-H
        dist = {}
        Goff = G.subgraph((set(G)-P) | safe)
        for z, d in nx.multi_source_dijkstra_path_length(Goff, sorted(safe), weight=None).items():
            if z not in P:
                dist[z] = d
        j0 = min(range(1, r), key=lambda j: sum(t==j for t in dist.values()))
        K = G.subgraph(U | {z for z, d in dist.items() if d <= j0}).copy()
        Z = H | (U-safe) | {z for z, d in dist.items() if d == j0}
        assert all(x in Z or y in Z for x, y in nx.edge_boundary(G, K))
        C["cuts"] += 1
        # The surviving disjoint rungs are an actual maximum packing.
        W = []
        for i, j in zip(I, J):
            M = G.subgraph((set(K) - U) | {X[i], Y[j]})
            if nx.has_path(M, X[i], Y[j]):
                W.append((X[i], Y[j]))
        C["retained"] += len(W)
        S = {x if rng.randrange(2) else y for x, y in W}
        M = K.subgraph(set(K)-S)
        D = set(X)
        for cc in nx.connected_components(M):
            if cc.intersection(X):
                assert not cc.intersection(Y)
                D.update(cc)
        assert all(x in Z | S or y in Z | S for x, y in nx.edge_boundary(G, D))
        assert nx.shortest_path_length(K.subgraph(D), X[0], X[-1]) == len(X)-1
        C["separations"] += 1
        R = {}
        for k, rail in enumerate((X, Y)):
            tips = {p[k] for p in W}
            for i, x in enumerate(rail):
                R[x] = len(set(rail[:i+1]) & tips)
        Q = nx.shortest_path(K, X[0], X[-1])
        i = 0
        for j, y in enumerate(Q[1:], 1):
            if y not in U:
                continue
            x = Q[i]
            same = (x in X) == (y in X)
            assert abs(R[x]-R[y]) <= j-i + (0 if same else 5)
            C["rank_same" if same else "rank_across"] += 1
            i = j

check_order()
check_cut()
assert C["edits_2"] and C["edits_4"] and C["rank_across"]
for name, total in sorted(C.items()):
    print(name, total)
