"""Finite controls for the gate slabs and the shorter protected trials.

Run python -B expander_slab_checks.py with NetworkX. The slab fixtures
check the inner claims directly, without the large threshold C_b r L.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

import networkx as nx


def make_network(graph, left, right, demand):
    net = nx.DiGraph()
    s,z = -1,-2
    net.add_node(s,demand=-demand)
    net.add_node(z,demand=demand)
    for v in graph:
        net.add_edge((v,0),(v,1),capacity=1,weight=1)
        if v in left:
            net.add_edge(s,(v,0),capacity=len(graph)+1,weight=0)
        if v in right:
            net.add_edge((v,1),z,capacity=len(graph)+1,weight=0)
        for w in graph[v]:
            net.add_edge((v,1),(w,0),capacity=len(graph)+1,weight=0)
    return net,s,z


def flow_clock(graph, left, right, p):
    net,s,z = make_network(graph,left,right,p)
    cost,flow = nx.network_simplex(net)
    res = nx.DiGraph()
    used = nx.DiGraph()
    for u,v,data in net.edges(data=True):
        if flow[u][v] > 0:
            res.add_edge(v,u,weight=-data["weight"])
            used.add_edge(u,v)
        if flow[u][v] < data["capacity"]:
            res.add_edge(u,v,weight=data["weight"])
    # The largest reduction on cancelling one unit cannot exceed cost.
    res.add_edge(s,z,weight=cost)
    for v in list(res):
        res.add_edge(-3,v,weight=0)
    pot = nx.single_source_bellman_ford_path_length(res,-3)
    delays = {v:max(0,pot[(v,1)]-pot[(v,0)]-1) for v in graph}
    h = pot[z]-pot[s]
    assert cost == p*h-sum(delays.values()) and 0 < h <= cost
    for v in graph:
        net[(v,0)][(v,1)]["weight"] = 1+delays[v]
    times = nx.single_source_dijkstra_path_length(net,s)
    assert h == times[z]
    start = {v:times[(v,0)] for v in graph}
    end = {v:times[(v,1)] for v in graph}
    paths = [[x[0] for x in row[1:-1:2]] for row in nx.all_simple_paths(used,s,z)]
    assert len(paths) == p and sum(map(len,paths)) == cost
    assert all(start[path[0]] == 0 and end[path[-1]] == h for path in paths)
    for path in paths:
        for a,b in zip(path,path[1:]):
            assert end[a] == start[b]
    assert not any(delays[v] for v in set(graph)-set(sum(paths,[])))
    return paths, start, end, delays


def fixtures():
    rng = Random(598721)
    results = Counter()
    for rep in range(12):
        p = rng.choice([2,3])
        width = rng.randint(p,p+6)
        n = rng.randint(65,90)
        g = nx.Graph()
        left = set(range(width))
        right = set(range(width*n-width,width*n))
        for i in range(width):
            nx.add_path(g,[j*width+i for j in range(n)])
        for j in range(n):
            col = [j*width+i for i in range(width)]
            if j == 0:
                nx.add_path(g,col)
            for a,b in combinations(col,2):
                if rng.random() < 0.18:
                    g.add_edge(a,b)
        for j in range(2,n-5,7):
            g.add_edge(j*width,(j+4)*width)
        paths, start, end, delays = flow_clock(g,left,right,p)
        assert nx.is_connected(g)
        results["paid delay vertices"] += sum(v>0 for v in delays.values())
        marks = sorted(end[v] for v in sum(paths,[]))
        breaks = [marks[(len(marks)*j)//5] for j in range(1,5)]
        slabs = []
        for low,high in zip(breaks,breaks[1:]):
            r = 3
            assert high-low >= 2*r
            src = [v for v in g if end[v]<=low]
            dst = [v for v in g if start[v]>=high]
            net,s,z = make_network(g,src,dst,0)
            cap, (aa,bb) = nx.minimum_cut(net,s,z)
            cut = {v for v in g if (v,0) in aa and (v,1) in bb}
            assert len(cut) == cap
            directed = nx.DiGraph()
            flow = nx.maximum_flow(net,s,z)[1]
            for a,b in net.edges:
                if flow[a][b]:
                    directed.add_edge(a,b)
            witnesses = []
            for _ in range(cap):
                route = nx.shortest_path(directed,s,z)
                directed.remove_edges_from(list(zip(route,route[1:])))
                sites = [x[0] for x in route[1:-1:2]]
                i = max(k for k,v in enumerate(sites) if end[v]<=low)
                j = next(k for k in range(i+1,len(sites)) if start[sites[k]]>=high)
                row = sites[i+1:j]
                assert sum(min(high,end[v])-max(low,start[v]) for v in row)>=high-low
                if all(low<=start[v] and end[v]<=high for v in row) and len(row)>=r:
                    witnesses.append(row)
            assert len(witnesses) >= cap-4*p
            if not witnesses:
                options = [[v for v in row if low<=start[v] and end[v]<=high] for row in paths]
                witnesses = [max(options,key=len)]
            assert all(len(row) >= r and nx.is_simple_path(g,row) for row in witnesses)
            assert len(set(sum(witnesses,[]))) == sum(map(len,witnesses))
            assert (4*p+2)*len(witnesses) >= cap+1
            slabs.append((cap,cut,witnesses))
            results["slabs"] += 1
        f,cut,_ = slabs[1]
        assert f == width
        assert f+1 <= 2*min(slabs[0][0]+1,slabs[2][0]+1)
        # The same cut serves either decision on which side to keep.
        for comp in nx.connected_components(nx.restricted_view(g,cut,[])):
            assert any(not (set(sum(slabs[i][2],[])) & comp) for i in (0,2))
            results["component choices"] += 1
    print("Gate clocks",dict(results))


def sampled_gates():
    rng = Random(7911663)
    out = Counter()
    # Tails from different trees may overlap ordinary paths. A graph
    # containing all separate prechosen linkages still has the rank.
    for _ in range(24):
        p = 3
        sink = 500
        extra = {100,101,102}
        chosen = nx.Graph()
        base = nx.circular_ladder_graph(18)
        starts = set(rng.sample(sorted(base),p))
        picks = rng.sample(sorted(base),30)
        for i in range(3):
            gate = 100+i
            chosen.add_edge(gate,sink)
            ends = picks[i*10:i*10+5]
            for j,v in enumerate(ends):
                nx.add_path(chosen,[v,picks[i*10+5+j],gate])
            for surviving in combinations(ends,3):
                net,s,z = make_network(base,starts,set(surviving),p)
                _,flow = nx.network_simplex(net)
                for a,b in base.edges:
                    if flow[(a,1)][(b,0)] or flow[(b,1)][(a,0)]:
                        chosen.add_edge(a,b)
                out["separate linkages"] += 1
        for x in starts:
            chosen.add_edge(x,501)
        fan = list(nx.node_disjoint_paths(chosen,501,sink,cutoff=3))
        assert len(fan)==3 and {row[-2] for row in fan}==extra
        out["three-gate unions"] += 1
    print("Tree contacts",dict(out))


def margins():
    checks = 0
    for j in range(1,201):
        delta = Q(j,800)
        tau = delta/4
        e = tau*tau/100000
        eta = e/8
        zeta = e/32
        for theta in (e/20,e/16):
            assert eta > zeta+theta
            assert 0 < eta < delta/2
            assert -delta+eta+theta < 0
            assert (1-3*e)*(1-tau/8)*(1+tau) > 1+2*eta
            assert (1-3*e)*(1+10*e) > 1+2*eta
            assert theta+(1-3*e)*(1+e) < 1-eta
            assert (1-3*e)*(2+10*e) < 2*(1+tau)
            assert 1-3*e > Q(1,2)
            assert 2*tau < delta
            assert Q(1,2-zeta)>Q(1,2)
            checks += 1
    print("Exact strict gains",checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    fixtures()
    sampled_gates()
    margins()
