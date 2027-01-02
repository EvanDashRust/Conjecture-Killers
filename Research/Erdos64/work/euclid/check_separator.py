"""Controls for the joint reduction, packed paths and exterior cycle lift."""
import itertools as it
from collections import Counter
from random import Random
import json
import networkx as nx


def prices(c, inc, x, y):
    # All actual ordinary segments with the requested outer labels.
    ans = []
    for a in sorted(inc[x] & set(c)):
        for b in sorted(inc[y] & set(c)):
            for p in nx.all_simple_paths(c, a, b):
                ans.append((x, *p, y))
    assert ans
    return ans


def reduce_at_joint(c, inc, old, hubs, a):
    """Old labels are distinct from the hub set. No edges between labels."""
    r = a//2 + 1
    xys = [p for x, y in it.product(sorted(old), sorted(hubs))
           for p in prices(c, inc, x, y)]
    best = min(xys, key=len)
    assert len(best)-1 > r+1
    assert all(len(p)-1 <= a for x, y in it.combinations(sorted(old), 2)
               for p in prices(c, inc, x, y))
    feet = set.union(*(inc[x] for x in old))
    d = nx.multi_source_dijkstra_path_length(c, feet, weight=None)
    deep = nx.node_connected_component(c.subgraph([v for v in c if d[v]+1 >= r]), best[r])
    w = None
    for v in best[1:r+1]:
        view = c.subgraph(set(c)-{v})
        if not any((deep - {v}) & comp and feet & comp for comp in nx.connected_components(view)):
            w = v
            break
    assert w is not None
    tail = set(nx.node_connected_component(c.subgraph(set(c)-{w}), best[-2]))
    assert not feet & tail
    prefix = best[:best.index(w)+1]
    assert not tail.intersection(prefix)
    assert all(set(c[v])-tail <= {w} for v in tail)
    assert set(best[best.index(w)+1:-1]) <= tail
    inc2 = {**inc, w: set(c[w]) & tail}
    lifts = []
    for y in sorted(hubs):
        if inc[y] & tail:
            for p in prices(c.subgraph(tail), inc2, w, y):
                pp = prefix[:-1] + p
                assert pp in xys and len(pp) == len(set(pp))
                lifts.append(pp)
    assert min(map(len,lifts)) == len(best)
    return len(lifts), len(prefix)-1, len(c)-len(tail), len({p[-1] for p in lifts})


def joint_checks():
    counts = Counter()
    for c in nx.graph_atlas_g():
        n = len(c)
        if not 3 <= n <= 6 or not nx.is_connected(c):
            continue
        for x, y in it.combinations(c, 2):
            a = max(len(p)+1 for p in nx.all_simple_paths(c, x, y))
            dist = nx.multi_source_dijkstra_path_length(c, {x,y}, weight=None)
            ws = sorted(j for j in c if dist[j]+2 > a//2+2)
            for j in ws:
                lift, pre, shr, k = reduce_at_joint(c, {-1:{x}, -2:{y}, -3:{j}},
                                                  {-1,-2}, {-3}, a)
                counts["atlas"] += 1
                counts["lifts"] += lift
    # Multiple incidences at the same label, different hubs and shared feet.
    rng = Random(87617)
    for _ in range(420):
        m = rng.randrange(2, 6)
        n = rng.randrange(2, 7)
        c = nx.Graph()
        c.add_edges_from([(i,m) for i in range(m)])
        c.add_edges_from((m+i,m+i+1) for i in range(6))
        c.add_edges_from((m+6,m+7+i) for i in range(n))
        c.add_edges_from((i,j) for i,j in it.combinations(range(m+7,m+7+n),2)
                         if rng.randrange(4)==0)
        inc = {-1:{0,1}, -2:{1}, -3:set(range(m)), -4:{m+7},
               -5:set(range(m+8,m+7+n)), -6:{m+6,m+7}}
        a = max(len(p)-1 for x, y in it.combinations([-1,-2,-3], 2)
                for p in prices(c,inc,x,y))
        lift, pre, shr, k = reduce_at_joint(c,inc,{-1,-2,-3},{-4,-5,-6},a)
        counts["multi"] += 1
        counts["multi_lifts"] += lift
        counts["hubs"] += k
        counts["positive_tolls"] += pre > 0
        counts["pruned_vertices"] += shr
    assert counts["atlas"] and counts["multi_lifts"] > 420
    print("one old joint", json.dumps(counts, sort_keys=True))


def masks(c, inc):
    return sorted({sum(1 << j for j in p[1:-1]) for x,y in it.combinations(inc, 2)
                   for p in prices(c,inc,x,y)})


def packing_checks():
    rng = Random(81575)
    counts = Counter()
    for c in nx.graph_atlas_g():
        if not 2 <= len(c) <= 6 or not nx.is_connected(c):
            continue
        for _ in range(10):
            labs = range(-rng.randrange(2,6),0)
            inc = {x:set(rng.sample(list(c),rng.randrange(1,len(c)+1))) for x in labs}
            paths = masks(c,inc)
            dp = {0: 0}
            for p in paths:
                for used, val in list(dp.items()):
                    if not used & p:
                        dp[used|p] = max(dp.get(used|p, 0), val+1)
            q = max(dp.values())
            m = min((i for i in range(1 << len(c)) if all(p & i for p in paths)),
                    key=int.bit_count)
            assert q <= m.bit_count() <= 2*q
            if q == 1 and len(inc) >= 4:
                assert m.bit_count() == 1
            rem = c.subgraph(v for v in c if not (m >> v & 1))
            for child in nx.connected_components(rem):
                assert sum(bool(feet & child) for feet in inc.values()) <= 1
            counts["tests"] += 1
            counts["distinct_masks"] += len(paths)
            counts["tight"] += m.bit_count() == 2*q
    # Three terminal triangle. Two are needed to hit the possible ordinary edges.
    assert masks(nx.complete_graph(3), {-1:{0},-2:{1},-3:{2}}) == [3,5,6,7]
    assert counts["tight"]
    print("packing", json.dumps(counts, sort_keys=True))


def forest_checks():
    # Explicit path bundles on h hubs and a virtual old-label vertex.
    # Expand the old vertex into one terminal per incident selected edge,
    # reconnecting exactly two of them by a single fresh exterior path.
    counts = Counter()
    for n in range(2, 6):
        pairs = list(it.combinations(range(n), 2))
        for flags in range(1 << len(pairs)):
            g = nx.Graph()
            g.add_nodes_from(range(n))
            g.add_edges_from(p for i,p in enumerate(pairs) if flags >> i & 1)
            cycles = nx.cycle_basis(g)
            if not cycles:
                assert g.number_of_edges() <= n-1
                counts["forest"] += 1
            for vertices in cycles:
                es = list(zip(vertices,vertices[1:]+vertices[:1]))
                # Lengths from 3 through 7 on each edge, signed excess +1.
                # The one exterior, when used, costs 2 (debt 2).
                add = 2 if 0 in vertices else 0
                target = 1 << (3*len(es)+add-1).bit_length()
                assert target <= 7*len(es)+add
                todo = target-add-3*len(es)
                closed = nx.Graph()
                fresh = n
                actual = []
                for x, y in es:
                    if not x or not y:
                        actual.append(fresh)
                        x,y = (fresh,y) if x == 0 else (x,fresh)
                        fresh += 1
                    p = 3+min(todo,4)
                    todo -= p-3
                    path = [x,*range(fresh,fresh+p-1),y]
                    fresh += p-1
                    nx.add_path(closed, path)
                if actual:
                    assert len(actual) == 2
                    nx.add_path(closed,[actual[0],fresh,actual[1]])
                assert nx.is_connected(closed) and len(closed)==target
                assert all(d==2 for _,d in closed.degree)
                counts["external" if actual else "internal"] += 1
    # A parallel pair also closes. Two one-unit excess intervals absorb debt 2.
    assert (3+3+2) == 8 and 7+7+2 == 16
    print("single-bank circuit lifts", json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    packing_checks()
    joint_checks()
    forest_checks()
