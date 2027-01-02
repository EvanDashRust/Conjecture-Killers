"""Exact two-terminal vertex ages without enumerating all terminal paths.

Usage: python -B age_sweep.py graph.json
The input object has s, t and edges [u,v] or [u,v,positive_integer].
Vertices are integers. A null age means no simple terminal path visits it.
"""
import json
import sys
from itertools import combinations
import networkx as nx


def joint(h, x, y, s, t):
    """Cheapest vertex-disjoint connection to the pair, either order."""
    f = nx.DiGraph()
    for z in h:
        f.add_node((z,0), demand=-int(z in (x,y)))
        f.add_node((z,1), demand=int(z in (s,t)))
        f.add_edge((z,0), (z,1), weight=0, capacity=1)
    for i,j,w in h.edges(data='weight',default=1):
        for u,v in ((i,j),(j,i)):
            if u not in (s,t) and v not in (x,y):
                f.add_edge((u,1),(v,0), weight=w, capacity=1)
    return nx.min_cost_flow_cost(f)


def geodesics(g, x, y):
    left = nx.single_source_dijkstra_path_length(g, x)
    right = nx.single_source_dijkstra_path_length(g, y)
    d = left[y]
    return d, {i for i in left.keys() & right.keys() if left[i]+right[i] == d}


def sweep(g, s, t):
    if g.is_directed() or g.is_multigraph() or s == t or not nx.has_path(g,s,t):
        raise ValueError("Use distinct connected poles in a simple undirected graph")
    if nx.number_of_selfloops(g) or any(type(w) != int or w <= 0
                                       for u,v,w in g.edges(data='weight',default=1)):
        raise ValueError("Require no loops and positive integer weights")
    start, f = geodesics(g,s,t)
    ages = {x:start for x in f}
    history = [{'price':start,'new':sorted(f),'witnesses':[]}]
    while len(f) < len(g):
        h = g.subgraph(f).copy()
        best = None
        insert = set()
        providers = []
        tau = {}
        for z in nx.connected_components(g.subgraph(set(g)-f)):
            for x,y in combinations(sorted(nx.node_boundary(g,z)),2):
                if (x,y) not in tau:
                    tau[x,y] = joint(h,x,y,s,t)
                access = tau[x,y]
                if best is not None and access+2 > best:
                    continue
                local = g.subgraph(z | {x,y}).copy()
                if local.has_edge(x,y):
                    local.remove_edge(x,y)
                p, sites = geodesics(local,x,y)
                cost = access+p
                if best is None or cost < best:
                    best = cost
                    insert.clear()
                    providers.clear()
                if cost == best:
                    new = sorted(z & sites)
                    insert.update(new)
                    providers.append({'pair':[x,y], 'access':access,
                                      'inside':p,'sites':new})
        if best is None:
            break
        assert best > history[-1]['price'] and insert.isdisjoint(f) and insert
        ages.update({x:best for x in insert})
        history.append({'price':best, 'new':sorted(insert),
                        'witnesses':sorted(providers,key=lambda p:(p['pair'],p['sites']))})
        f |= insert
    return {i:ages.get(i) for i in sorted(g)}, history


def load_graph(obj):
    g = nx.Graph()
    g.add_nodes_from(obj.get('vertices', []))
    for e in obj['edges']:
        if len(e) not in (2,3) or g.has_edge(*e[:2]):
            raise ValueError("Bad edge or duplicate")
        g.add_edge(*e[:2], weight=e[2] if len(e)==3 else 1)
    if any(type(i)!=int for i in g):
        raise ValueError("Use integer names")
    return g


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        obj = json.load(f)
    ages, layers = sweep(load_graph(obj), obj['s'], obj['t'])
    print(json.dumps({'ages':ages,'layers':layers}, indent=2))
