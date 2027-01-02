"""Finite checks of physical turns, local blocks and the strict parity loss.

Run python -B expander_mesh_checks.py with NetworkX. The small graph models
test geometry and accounting only. They do not assert the analytic inputs.
"""
from collections import Counter
from itertools import product
from random import Random

import networkx as nx


def pairings(rows):
    if not rows:
        yield []
        return
    p = rows[0]
    for i, r in enumerate(rows[1:], 1):
        if r <= p+1:
            continue
        for rest in pairings(rows[1:i]+rows[i+1:]):
            yield [(p,p+1,r,r+1)] + rest


def strict_parity():
    cnt = Counter()
    for k in range(4, 11, 2):
        for pairs in pairings(list(range(k))):
            cnt["pairings"] += 1
            for use in product(((0,1), (2,3), (1,3)),repeat=k//2):
                occ = [[] for _ in range(k+1)]
                for pair, row in zip(pairs,use):
                    bits = [int(i in row) for i in range(4)]
                    assert bits[0] <= bits[1] and bits[2] <= bits[3]
                    assert sum(bits) == 2
                    for v,c in zip(pair,bits):
                        occ[v].append(c)
                cnt["all-longitudinal assignments"] += 1
                assert not (occ[0] == [1] and occ[-1] == [1] and
                            all(len(set(x)) == 1 for x in occ))
    return dict(cnt)


def detour_route(a,b,t,left,right):
    # Units of parameter have rail increments a,b. Use a single true
    # detour of price p. Other rungs have price one. Both end choices are
    # on the faster rail. A zero-width crossing uses opposite rails.
    scale = (a,b)
    fast = int(a < b)
    margin = 18
    p = 2*(margin-1)*min(a,b)
    N = t+2*margin
    L, R = margin, margin+t
    path = [(fast,0)]

    def go(target):
        rail, s = path[-1]
        stop = target*scale[rail]
        inc = 1 if stop > s else -1
        path.extend((rail,u) for u in range(s+inc,stop+inc,inc))

    def switch(v, dst):
        go(v)
        if path[-1][0] != dst:
            path.append((dst,v*scale[dst]))

    switch(L-1, left)
    go(L)
    path.extend((2,i) for i in range(1,p))
    path.append((right,R*scale[right]))
    if t >= 3:
        switch(L+1, 1-right)
    switch(R+1, fast)
    go(N)
    assert path[-1] == (fast,N*scale[fast])
    assert len(set(path)) == len(path)
    true = 0
    for (r,x), (s,y) in zip(path,path[1:]):
        if r == s:
            assert abs(x-y) == 1
        elif r < 2 and s < 2:
            assert x % scale[r] == 0 and x*scale[s] == y*scale[r]
            true += 1
    # Compare with sum of margins and losses on the turns.
    total = N*(a+b)
    assert total-p-4*(a+b) <= len(path)-1-true
    assert len(path)-1-true <= total+p
    assert total-(2*min(a,b)+4*(a+b)) <= len(path)-1-true
    return len(path)-1


def physical():
    routes = edges = 0
    for a,b,t,i,j in product(range(1,8),range(1,8),range(10),range(2),range(2)):
        if i == j and t == 0:
            continue
        edges += detour_route(a,b,t,i,j)
        routes += 1

    # Two nearest detour tips face an intervening switching position.
    # Their respective rail separations there are strictly above p/2,q/2.
    guard = 0
    for p,q,i,j,u,v in product(range(1,31),range(1,31),range(2),
                               range(2),range(1,4),range(1,4)):
        pre = (p//2+u,p//2+v)
        post = (q//2+v,q//2+u)
        piece = pre[i]+post[j]
        # If i=j this is a same-rail displacement. Else it is the
        # inversion sum with the separating negligible-price rung.
        assert 2*piece > p+q
        guard += 1
    return routes, edges, guard

def blocks():
    rng = Random(11607)
    total = charged = 0
    for _ in range(180):
        m = rng.randrange(6,25)
        y = nx.Graph()
        for i in range(2):
            nx.add_path(y,[(i,j) for j in range(m+1)])
        y.add_edge((0,0),(1,0))
        y.add_edge((0,m),(1,m))
        w = [(0,0)]
        for j in sorted(rng.sample(range(1,m),rng.randrange(1,m))):
            w.extend([(2,j),(rng.randrange(2),j)])
        w.append((1,m))
        nx.add_path(y,w)
        for j in range(rng.randrange(2*m)):
            joint = (rng.randrange(2),rng.randrange(1,m))
            if rng.randrange(2):
                nx.add_path(y,[joint,(3,j),(4,j)])
            else:
                nx.add_cycle(y,[joint,(3,j),(4,j)])
        pole = next(s for s in nx.biconnected_components(y)
                    if (0,0) in s and (1,m) in s)
        k = y.subgraph(pole)
        assert set(w).issubset(pole)
        assert nx.is_biconnected(k)
        lows = {x for x in y if y.degree(x)<3}
        assert sum(k.degree(x)<3 for x in k) <= len(lows)
        for x in k:
            if k.degree(x) >= 3 or x in lows:
                continue
            h = next(v for v in y[x] if v not in k)
            part = nx.node_connected_component(y.subgraph(set(y)-pole),h)
            assert part.intersection(lows)
            assert set(nx.node_boundary(y,part)) == {x}
            charged += 1
        total += 1
    return total, charged


def selection():
    rng = Random(320181)
    tested = 0
    for _ in range(6000):
        # Multiply each actual arc price by 100 for exact integer tests.
        k = rng.randrange(8,100)
        cells = [rng.randrange(50,100) for _ in range(k)]
        delta = rng.randrange(34)
        rho = 100
        W = sum(cells)
        cost = 0
        offers = []

        for w in cells:
            if rng.randrange(2):
                cost += rng.randrange(100-delta,101)*w
            else:
                base = rng.randrange(50,101)*w
                upper = rng.randrange(100,201)*w
                cost += base
                offers.append(upper-base)
        assert cost <= 100*W
        for e in offers:
            if cost >= (100-delta)*W:
                break
            cost += e
        assert (100-delta)*W <= cost <= 100*W + 200*rho
        tested += 1
    return tested


def main():
    print("forced slack", strict_parity())
    print("routes, edges, guards", physical())
    print("blocks and new losses", blocks())
    print("price budgets", selection())


if __name__ == "__main__":
    main()
