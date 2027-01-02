"""Finite controls for radial_time_{dual,guard,lift,menus}. Run with NetworkX."""
from fractions import Fraction
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(217014)


def joint_clock(p, layers, width, pattern, targets, h, ell):
    """Build a tight clock in which the moving arm can change arbitrarily."""
    source, terminal = "a", "d"
    H = layers*(width+1)+1
    old = [[source] for _ in range(p-1)]
    new = [[source] for _ in range(p)]
    clock = {source: (0, 0), terminal: (H, H)}
    G = nx.Graph()
    for i in range(layers):
        time = 1+i*(width+1)
        waits = [("w", i, j) for j in range(p-1)]
        for j, v in enumerate(waits):
            old[j].append(v)
            clock[v] = time, time+width
        moving = [("m", i, j) for j in range(width+1)]
        for j, v in enumerate(moving):
            clock[v] = time+j, time+j
            if targets:
                G.add_edge(v, rng.choice(waits))
        rng.shuffle(waits)
        for j, arm in enumerate(new):
            if j == pattern[i]:
                arm.extend(moving)
            else:
                arm.append(waits.pop())
    for arm in old+new:
        arm.append(terminal)
        nx.add_path(G, arm)
        for u, v in zip(arm, arm[1:]):
            assert clock[v][0] == clock[u][1]+1
    for u, v in G.edges:
        assert clock[v][0] <= clock[u][1]+1
        assert clock[u][0] <= clock[v][1]+1
    for arms in [old, new]:
        # Dual equality certifies optimality independently at both ranks.
        interiors = [v for arm in arms for v in arm[1:-1]]
        assert len(interiors) == len(set(interiors))
        cost = sum(len(arm)-1 for arm in arms)
        assert cost == len(arms)*H - sum(b-a for a, b in clock.values())
    B = set(v for arm in old for v in arm)
    t = sum(len(arm)-1 for arm in old)
    assert t < h and cost > 4*p*h and 2 <= ell < h
    alpha = min(clock[arm[h]][0] for arm in new if len(arm) > h)
    E = {v for v, (a, b) in clock.items() if a <= alpha < b}
    assert E <= B and len(E) <= p-1
    F = G.subgraph(set(G)-E)
    paths = nx.multi_source_dijkstra_path(F, B-E, cutoff=ell-1, weight=None)
    all_prefix = []
    all_suffix = []
    for arm in new:
        j = max(k for k, v in enumerate(arm) if clock[v][0] <= alpha)
        assert 0 < j <= h
        prefix, tail = arm[:j+1], arm[j:]
        all_prefix.append(prefix)
        if len(tail) <= 2*ell+1:
            all_suffix.append(tail)
            continue
        u = tail[2*ell]
        if u not in paths:
            assert nx.shortest_path_length(F, tail[ell], u) == ell
            return 1, 0
        connector = paths[u][::-1]
        v = connector[-1]
        assert clock[v][0] > alpha
        old_arm = next(a for a in old if v in a)
        walk = tail[:2*ell] + connector + old_arm[old_arm.index(v)+1:]
        simple = []
        for w in walk:
            if w in simple:
                simple = simple[:simple.index(w)]
            simple.append(w)
        assert nx.is_simple_path(G, simple)
        assert simple[-1] == terminal
        assert len(simple)-1 <= 3*ell+t
        all_suffix.append(simple)
    left = max(range(p), key=lambda j: len(all_prefix[j]))
    right = max((j for j in range(p) if j != left), key=lambda j: len(all_prefix[j]))
    P, Q = all_prefix[left], all_prefix[right]
    U, V = all_suffix[left], all_suffix[right]
    assert len(P) == h+1
    assert not set(U[1:]+V[1:]).intersection(P+Q)
    u = next(z for z in U if z in set(V))
    cycle = P + U[1:U.index(u)+1] + V[:V.index(u)][::-1] + Q[:-1][::-1]
    assert cycle[0] == cycle[-1] and len(set(cycle)) == len(cycle)-1
    assert all(G.has_edge(a, b) for a, b in zip(cycle, cycle[1:]))
    for arm in [P, Q]:
        remaining = G.subgraph((set(G)-B) | set(arm))
        assert nx.shortest_path_length(remaining, arm[0], arm[-1]) == len(arm)-1
    r = 2
    near = set(P) & B
    if set(Q)-B:
        near |= set(P) & set(nx.multi_source_dijkstra_path_length(
            G.subgraph(set(G)-B), set(Q)-B, cutoff=r, weight=None))
    assert len(near) <= (2*r+6)*(t+2)
    return 2, int(len(Q) > h//4)


def clocks():
    trials = [0, 0, 0]
    for p in range(2, 6):
        layers, width, ell = 9*p+2, 600, 24
        for stagger, targets, split in product(range(2), repeat=3):
            active = [0, 1, 0] if stagger else [0, 0, 0]
            active += [rng.randrange(p) for _ in range(layers-len(active))]
            h = (2*width-ell//2 if stagger else width-ell//2)
            if split:
                h -= 3*ell
            result, long_other = joint_clock(p, layers, width, active, targets, h, ell)
            trials[result-1] += 1
            trials[2] += long_other
    assert min(trials) > 0
    print("bounded removal / genuine cycle / second long prefix", *trials)


def seams():
    boards = [0, 0]
    cases = [0, 0, 0]
    for T in nx.graph_atlas_g():
        if len(T) < 4 or min(dict(T.degree).values()) < 3 or nx.node_connectivity(T) < 3:
            continue
        boards[0] += 1
        for f, e in combinations(T.edges, 2):
            if set(e).intersection(f):
                continue
            G = T.copy()
            G.remove_edges_from([f, e])
            assert nx.is_connected(G)
            if list(nx.bridges(G)):
                continue
            cuts = list(nx.articulation_points(G))
            assert len(cuts) <= 1 and not set(cuts) & set(f+e)
            boards[1] += 1
            blocks = list(nx.biconnected_components(G))
            assert len(blocks) == 1+len(cuts)
            for points in blocks:
                a, b = sorted((set(e)|set(cuts)) & points)
                if G.has_edge(a, b):
                    H = G.copy()
                    H.remove_edge(a, b)
                    paths = [[a,b], nx.shortest_path(H, a, b)]
                    cases[0] += 1
                else:
                    paths = list(nx.node_disjoint_paths(G, a, b, cutoff=2))
                    assert len(paths) >= 2
                    paths = paths[:2]
                    cases[1] += 1
                for path in paths:
                    assert set(path) <= points
                    if set(f) <= set(path):
                        j, k = sorted(map(path.index, f))
                        assert j+1 < k and path[j+1] in path[1:-1]
                        cases[2] += 1
    print("atlas capped skeletons / surviving disjoint pairs", *boards)
    print("direct / nonadjacent / marker witness", *cases)


def zigzags():
    total = 0
    for k in range(2, 9):
        for picks in product(range(3), repeat=k):
            tips = [4*i+picks[i] for i in range(k)]
            ends = [6*k-i for i in range(k)]
            routes = [[tips[i], 7*k+i, ends[i]] for i in range(k)]
            path = []
            for i, route in enumerate(routes):
                leg = route if i % 2 == 0 else route[::-1]
                if path:
                    start, stop = path[-1], leg[0]
                    gap = 1 if start < stop else -1
                    path.extend(range(start+gap, stop, gap))
                path.extend(leg)
            assert len(path) == len(set(path))
            assert set(path).issuperset(tips+ends)
            total += 1
    print("simple alternating paths", total)


def scales():
    trials = 0
    for d in range(6, 150):
        theta = Fraction(1, 1001*d)
        m = 1-40*d*theta
        B = m-4*theta
        tiers = [B-k*theta for k in (20,14,8)]
        assert m > Fraction(9,10)
        assert B-4*theta > Fraction(1,2)
        assert all(x < y-3*theta for x, y in zip(tiers, tiers[1:]))
        assert all(x-4*theta > m-40*theta for x in tiers)
        assert 10*theta/100 < theta/2 < 2*theta
        trials += 1
    print("tier and exponent controls", trials)


if __name__ == "__main__":
    clocks()
    seams()
    zigzags()
    scales()
