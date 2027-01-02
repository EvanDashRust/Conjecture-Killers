"""Finite checks for radial_{turn_gcd,signed_labels,ap_*}. Run with NetworkX."""
from fractions import Fraction
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(64_20270102)


def arithmetic():
    count = 0
    for g in range(1, 49):
        W = 4*g+5
        for d in range(1, g+1):
            for deficit in range(8*W, 10*W+1):
                q, r = divmod(deficit, d)
                assert 0 <= q <= 11*W and 0 <= r <= g
                assert d*q+r == deficit
                count += 1
    for x in combinations(range(12), 4):
        p = [rng.randrange(1,10**6) for _ in x]
        def saving(i, j):
            return p[i]+p[j]+x[i]-x[j]
        assert saving(0,1)+saving(2,3)-saving(0,2)-saving(1,3) == 2*(x[2]-x[1])
    print("bounded step deficits / four-tip cancellations", count, 495)


def marker_test():
    counts = [0,0,0]
    for b, u in [(3,4),(4,5),(5,6),(8,9)]:
        for trial in range(4):
            K = nx.Graph()
            positions = []
            for row in range(b):
                cols = list(range(u))
                rng.shuffle(cols)
                if trial == 0 and row == b-1:
                    target = positions[0][0][1]
                    idx = cols.index(target)
                    cols[-1], cols[idx] = cols[idx], cols[-1]
                sites = [(row,j) for j in range(1,u-1)]
                nx.add_path(K, sites)
                for j, col in enumerate(cols):
                    z = sites[min(len(sites)-1,max(0,j-1))]
                    K.add_edge(z, col)
                positions.append([(sites[0],cols[0]),(sites[-1],cols[-1])])
            assert nx.node_connectivity(K) >= 3
            T = K.copy()
            for v, (a,d) in zip(["x","y"], [positions[0][0],positions[-1][-1]]):
                T.remove_edge(a,d)
                nx.add_path(T,[a,v,d])
            T.add_edge("x","y")
            assert nx.node_connectivity(T) >= 3
            counts[0] += 1
            counts[1] += int(positions[0][0][1] == positions[-1][-1][1])
            T.remove_edge("x","y")
            for v,z in K.edges:
                if not isinstance(v, tuple) or not isinstance(z, tuple):
                    continue
                G = T.copy()
                G.remove_edge(v,z)
                assert nx.edge_connectivity(G, v, z) >= 2
                counts[2] += 1
    assert min(counts) > 0
    print("split markers / same-label extremes / preserved rail links", *counts)


def pivots():
    counts = [0, 0, 0]
    for trial in range(300):
        G = nx.cycle_graph(1024)
        old = [[(i,j) for j in range(16)] + [700*i] for i in range(2)]
        for route in old:
            nx.add_path(G, route)
        arms = []
        for i in range(2):
            starts = rng.sample(range(30,676), 60)
            if trial % 3 == 1:
                starts.sort()
            elif trial % 3 == 2:
                starts.sort(reverse=True)
            targets = sorted(rng.randrange(16) for _ in starts)
            for j, (x, t) in enumerate(zip(starts, targets)):
                arms.append((i,t,x))
                G.add_edge((i,t),x)
        left, right = 30, 675
        routes, exceptions = [], set()
        for i in range(2):
            pairs = [(t,x) for side,t,x in arms if side == i and left <= x <= right]
            if not pairs:
                routes.append(old[i])
                continue
            t,x = min(pairs)
            routes.append(old[i][:t+1]+[x])
            exceptions.add((i,t))
            # L=1 leaves a ten-step margin.
            if x-left > right-x:
                right = x-11
            else:
                left = x+11
        assert right-left > 115
        a, d = [r[-1] for r in routes]
        option_1 = [(a+j)%1024 for j in range((d-a)%1024+1)]
        option_2 = [(a-j)%1024 for j in range((a-d)%1024+1)]
        middle = set(range(left,right+1))
        arc = next(Q for Q in (option_1,option_2) if middle <= set(Q))
        path = routes[0][:-1]+arc+routes[1][:-1][::-1]
        assert nx.is_simple_path(G, path)
        for side,t,x in arms:
            if x in middle:
                assert (side,t) not in path or (side,t) in exceptions
        counts[trial % 3] += 1
    print("changing two approaches, arbitrary / increasing / decreasing landings", *counts)


def owners():
    checks = 0
    for G in nx.graph_atlas_g():
        if not 4 <= len(G) <= 6 or not nx.is_connected(G):
            continue
        for x,c,y in product(G, repeat=3):
            if len({x,c,y}) < 3:
                continue
            for V in nx.connected_components(G.subgraph(set(G)-{x,c,y})):
                if not G[x].keys() & V or not G[y].keys() & V:
                    continue
                H = G.subgraph(V|{x,y})
                options = [(1+nx.shortest_path_length(H.subgraph(V|{y}),a,y),a)
                           for a in G[x] if a in V]
                d,a = min(options)
                assert nx.shortest_path_length(G.subgraph(set(G)-{x,c}),a,y) == d-1
                checks += 1
    print("first contact from the open side", checks)


def prices():
    for i in range(1, 250):
        eta = Fraction(i, 500)
        eps = eta/11
        h, ell, L = 1-eps, 1-2*eps, 1-3*eps/2
        assert 1-eta < ell < L < h < 1
        assert L-ell == h-L == eps/2
    print("strict margins under fixed tolerance", 249)


if __name__ == "__main__":
    arithmetic()
    marker_test()
    pivots()
    owners()
    prices()
