"""Finite checks for growing-cycle arithmetic and nested anchor lifting.

Run python -B expander_growth_checks.py with NetworkX. The layered
fixtures test the stated interfaces independently of first-order guards.
"""

from collections import Counter
from fractions import Fraction as F
from random import Random

import networkx as nx


def check_circle(circle):
    assert circle[0] == circle[-1]
    assert len(circle) >= 4 and len(set(circle)) == len(circle)-1


def edges(walk):
    return zip(walk, walk[1:])


def arc_cost(graph, walk):
    return sum(graph[a][b]["weight"] for a, b in edges(walk))


def through_pair(graph, x, y):
    rays = list(nx.node_disjoint_paths(graph, x, y, cutoff=2))
    assert len(rays) == 2
    circ = rays[0]+rays[1][-2::-1]
    check_circle(circ)
    return rays


def ancestral_returns():
    rng = Random(903161)
    out = Counter()
    for r in range(7):
        seed = list(range(32))+[0]
        active = seed[:]
        H = nx.Graph()
        pieces = []
        parent = []
        owner = {}
        def add_piece(path, ancestor):
            idx = len(pieces)
            pieces.append(path)
            parent.append(ancestor)
            for v in path:
                owner.setdefault(v,idx)
            for a,b in edges(path):
                assert not H.has_edge(a,b)
                H.add_edge(a,b,weight=rng.randint(1,3000))
            return idx
        add_piece(seed,None)
        leaves = [0]
        for generation in range(4):
            children = []
            replacements = {}
            n = len(owner)
            for i in leaves:
                piece = pieces[i]
                slots = ([1,8,15,22] if i == 0 else [1,4])
                for s in slots:
                    x,y = piece[s],piece[s+2]
                    path = [x]+list(range(n,n+6))+[y]
                    n += 6
                    idx = add_piece(path,i)
                    children.append(idx)
                    replacements[x] = path
                    out["new ears"] += 1
            lifted = [active[0]]
            j = 0
            while j < len(active)-1:
                x = active[j]
                if x in replacements:
                    segment = replacements.pop(x)
                    j += 2
                    assert active[j] == segment[-1]
                else:
                    segment = active[j:j+2]
                    j += 1
                lifted.extend(segment[1:])
            assert not replacements
            check_circle(lifted)
            assert all(H.has_edge(x,y) for x,y in edges(lifted))
            active = lifted
            leaves = children
            assert nx.is_biconnected(H)
            for _ in range(50):
                x,y = rng.sample(list(owner),2)
                ancestors = set()
                for z in (x,y):
                    j = owner[z]
                    while j is not None:
                        ancestors.add(j)
                        j = parent[j]
                assert 0 in ancestors and len(ancestors) <= 1+2*(generation+1)
                return_graph = H.edge_subgraph([e for i in ancestors
                                                for e in edges(pieces[i])]).copy()
                A, B = through_pair(return_graph,x,y)
                outside = [x,-1,-2,y]
                test = return_graph.copy()
                for a,b in edges(outside):
                    test.add_edge(a,b,weight=rng.randint(1,10000))
                cycles = [A+outside[-2::-1], B+outside[-2::-1], A+B[-2::-1]]
                for circle in cycles:
                    check_circle(circle)
                vals = [arc_cost(test,row) for row in cycles]
                assert vals[0]+vals[1]-vals[2] == 2*arc_cost(test,outside)
                out["ancestral pair identities"] += 1
                out["both on retired parts"] += x not in active and y not in active
                out["smaller return graph"] += len(return_graph) < len(H)
    assert out["both on retired parts"] > 0
    print("Ancestral support",dict(out))


def shared_stops():
    rng = Random(223072)
    out = Counter()
    for n in range(4,12):
        # The base has spokes with a common pole; a second graph uses
        # separate rim edges. The auxiliary stop names are genuine sites.
        for spokes in (True,False):
            H = nx.Graph()
            windows = {}
            returns = {}
            base = nx.wheel_graph(n+1)
            owner = [(0,i+1) if spokes else (i+1,(i+1)%n+1) for i in range(n)]
            for a,b in base.edges:
                if not any({a,b} == {x,y} for x,y in owner):
                    H.add_edge(a,b,weight=rng.randint(2,70))
            for i, (a,b) in enumerate(owner):
                left = 100+10*i
                right = left+4
                windows[i] = list(range(left,right+1))
                path = [a]+windows[i]+[b]
                for x,y in edges(path):
                    H.add_edge(x,y,weight=rng.randint(1,70))
            for j in range(n):
                # Add a separate external stop adjacent to the right
                # contact on j and the left contact on j+1 via two arms.
                x,y = windows[j][-1], windows[(j+1)%n][0]
                A,B = through_pair(H,x,y)
                via = [x,1000+3*j,1001+3*j,1002+3*j,y]
                returns[j] = (A,B,via)
            projected = [windows[0][0]]
            doubled = 0
            for j, (A,B,via) in returns.items():
                for x,y in edges(via):
                    H.add_edge(x,y,weight=rng.randint(1,40))
                projected.extend(windows[j][1:]+via[1:])
                rows = [A+via[-2::-1],B+via[-2::-1],A+B[-2::-1]]
                for row in rows:
                    check_circle(row)
                vals = [arc_cost(H,row) for row in rows]
                pair = vals[0]+vals[1]-vals[2]
                assert pair == 2*arc_cost(H,via)
                doubled += pair
                out["separate common returns"] += 1
            check_circle(projected)
            assert 2*arc_cost(H,projected)-doubled == 2*sum(
                    arc_cost(H,w) for w in windows.values())
            out["single physical cycles"] += 1
            out["shared pole cycles"] += spokes
    print("Deleted-site tests",dict(out))


def nested_prices():
    # At each refinement, replace every heavy by an inherited minimum
    # or a more expensive paid path. All interiors are globally private.
    rng = Random(852688)
    totals = Counter()
    for _ in range(50):
        L = 20
        current = list(range(9))+[0]
        light = {}
        costs = {}
        site = 9
        for a,b in edges(current):
            light[a,b] = False
            costs[a,b] = rng.randint(200,700)
        for step in range(5):
            price = sum(costs[e] for e in edges(current))
            loss = sum(costs[e] for e in edges(current) if light[e])
            old = [current[0]]
            cheaper = [current[0]]
            expected = 0
            for a,b in edges(current):
                d = costs[a,b]
                if light[a,b]:
                    segment = [a,b]
                    original = segment
                else:
                    original = [a,site,b]
                    site += 1
                    segment = [a,site,site+1,site+2,b]
                    site += 3
                    ds = [d//2,d-d//2]
                    for e,c in zip(edges(original),ds):
                        costs[e] = c
                    c1,c2 = rng.randint(150,500),rng.randint(150,500)
                    # The later cost can only increase, even if the
                    # physically remaining minimum took a dearer route.
                    c1 = max(c1,d//2)
                    c2 = max(c2,d-d//2)
                    if c1+c2 == d:
                        c2 += 1
                    alt = [c1,2,3,c2]
                    for j,(e,c) in enumerate(zip(edges(segment),alt)):
                        costs[e] = c
                        light[e] = j in (1,2)
                    assert sum(alt) >= d and 5*L <= c1+c2
                    totals["paid route changes"] += 1
                expected += sum(costs[e] for e in edges(segment))
                old.extend(segment[1:])
                cheaper.extend(original[1:])
            check_circle(old)
            check_circle(cheaper)
            assert price == sum(costs[e] for e in edges(cheaper))
            new_price = sum(costs[e] for e in edges(old))
            new_loss = sum(costs[e] for e in edges(old) if light[e])
            assert new_price == expected and new_price >= price
            assert F(new_loss,new_price) <= F(loss,price) + F(1,L)
            current = old
            totals["two lifts"] += 1
    print("Repeated projection",dict(totals))


def shelf():
    checks = Counter()
    for denominator in range(9,200):
        gamma = F(1,denominator)
        theta = 3*gamma/5
        x = theta/4
        assert 3*x < theta
        while x+theta < 1:
            y = x+theta
            x = y-theta/2
            if y <= F(1,2):
                rho = y-x
                steps = int(8/rho)+1
                q = 1-(theta+y)/2
                assert theta < y and max(x,1-y) < q < 1-theta
                assert 3-steps*rho/2 < 0
                assert 2*x < 1
                checks["middle"] += 1
            else:
                assert 0 < x < y
                checks["upper"] += 1
        assert x+theta > 1
        checks["complete ladders"] += 1
    print("Fixed-exponent margins",dict(checks))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ancestral_returns()
    shared_stops()
    nested_prices()
    shelf()
