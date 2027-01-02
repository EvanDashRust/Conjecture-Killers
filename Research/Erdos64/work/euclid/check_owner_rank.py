"""Nested parity rows including lost incidences, and opposing tree coordinates."""
from itertools import combinations, product
from collections import Counter
from random import Random
from functools import lru_cache
import networkx as nx

out = Counter()
rng = Random(649348)


def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            k = v.bit_length()
            if k in pivots:
                v ^= pivots[k]
            else:
                pivots[k] = v
                break
    return len(pivots)


def pairs(c):
    return list(zip(c,c[1:]+c[:1]))


def eligible(g, u, a, b):
    for i,j in product(sorted(a),sorted(b)):
        h = g.subgraph(u | {i,j})
        for p in nx.all_simple_paths(h,i,j):
            if len(p)>2:
                yield p


def nested(x, g, u, a, b, depth=0):
    ps = list(eligible(g,u,a,b))
    if not ps:
        return []
    m = min(map(len,ps))
    fresh = set().union(*(p[1:-1] for p in ps if len(p)==m))
    rows = []
    for z in nx.connected_components(g.subgraph(u-fresh)):
        labels = set(nx.node_boundary(g,z)) & (a | b | fresh)
        parts = [part for part in (a & labels, b & labels) if part]
        more = sorted(fresh & labels)
        parts += [{v} for v in more]
        if len(parts)<2:
            continue
        left, right = a & labels, b & labels
        for v in more:
            (left if len(left)<=len(right) else right).add(v)
        ps2 = list(eligible(g,z,left,right))
        assert ps2
        mm = min(map(len,ps2))
        keep = set().union(*(p[1:-1] for p in ps2 if len(p)==mm))
        available = nx.Graph()
        available.add_nodes_from(range(len(parts)))
        d = 10**9
        for i,j in combinations(range(len(parts)),2):
            for p in eligible(g,z,parts[i],parts[j]):
                d = min(d,len(p)-1)
                if set(p[1:-1]) <= keep:
                    available.add_edge(i,j)
        forest = nx.minimum_spanning_tree(available)
        active = list(forest.edges)
        for i in range(1,len(parts)):
            if not nx.has_path(forest,0,i):
                forest.add_edge(0,i)
        splits = []
        for i,j in active:
            f = forest.copy()
            f.remove_edge(i,j)
            splits.append(set(nx.node_connected_component(f,i)))
        lost = {v for v in z if set(x[v])-set(g[v])}
        rows.append((z, parts, d, lost, splits))
        out["nodes"] += 1
        out["nested"] += depth>0
        rows.extend(nested(x,g,z,left,right,depth+1))
    return rows


def corrected(x,g,rows,cycles,basis,h):
    values = []
    for z, parts, d, lost, splits in rows:
        if d <= h*(1+len(lost)):
            continue
        vertices = sorted(lost)
        allparts = parts + [{u} for u in vertices]
        aux = nx.Graph()
        aux.add_nodes_from(range(len(allparts)))
        for i,j in combinations(range(len(allparts)),2):
            for a,b in product(allparts[i],allparts[j]):
                f = g.subgraph(z | {a,b})
                # The ordinary interior condition excludes direct label edges.
                if a not in z and b not in z and f.has_edge(a,b):
                    f = f.copy()
                    f.remove_edge(a,b)
                if nx.has_path(f,a,b) and nx.shortest_path_length(f,a,b) <= h:
                    aux.add_edge(i,j)
                    break
        cc = {i:nx.node_connected_component(aux,i) for i in range(len(parts))}
        assert all(len(set(range(len(parts))) & group)==1 for group in cc.values())
        for side in splits:
            names = set().union(*(parts[i] for i in side))
            shadow = set().union(*(allparts[j] for i in side for j in cc[i])) & lost
            def value(c):
                main = 0
                for i,j in pairs(c):
                    if g.has_edge(i,j):
                        main += (i in names and j in z) or (j in names and i in z)
                    else:
                        main += (i in shadow)+(j in shadow)
                return main%2
            assert all(value(c)==0 for c in cycles if len(c)<=h)
            values.append(sum(value(c)<<i for i,c in enumerate(basis)))
            out["shadow_rows"] += bool(shadow)
    assert rank(values)==len(values)
    out['qualified_rows'] += len(values)


def incidence(g, F):
    comps = list(nx.connected_components(g.subgraph(F)))
    owner = {v:i for i,c in enumerate(comps) for v in c}
    if not comps:
        return
    rng.shuffle(comps)
    join = nx.utils.UnionFind(set(owner.values()))
    basis = nx.cycle_basis(g)
    rows = []
    allcost = []
    inside = []
    for z in nx.connected_components(g.subgraph(set(g)-F)):
        m = sorted(nx.node_boundary(g,z))
        if len(m)<2:
            continue
        t = nx.Graph()
        for x,y in combinations(m,2):
            H = g.subgraph(z | {x,y}).copy()
            if H.has_edge(x,y):
                H.remove_edge(x,y)
            t.add_edge(x,y,weight=nx.shortest_path_length(H,x,y))
        tree = nx.minimum_spanning_tree(t)
        for x,y,D in tree.edges(data=True):
            if join[owner[x]] != join[owner[y]]:
                join.union(owner[x], owner[y])
                out['global_forest'] += 1
                continue
            f = tree.copy()
            f.remove_edge(x,y)
            cut = nx.node_connected_component(f,x)
            def value(c):
                return sum((a in cut and b in z) or (b in cut and a in z)
                           for a,b in pairs(c))%2
            rows.append(sum(value(c)<<i for i,c in enumerate(basis)))
            lo = D["weight"]
            mcost = min(nx.shortest_path_length(g.subgraph(set(g)-z),i,j)
                        for i in cut for j in set(m)-cut
                        if nx.has_path(g.subgraph(set(g)-z),i,j))
            allcost.append(lo+mcost)
            for c in basis:
                if value(c):
                    assert len(c)>=lo+mcost
                    out['two_sided'] += 1
    assert rank(rows) == len(rows)
    assert all(i<=j for i,j in zip(sorted(allcost, reverse=True),
                                   sorted(map(len,basis), reverse=True)))
    out['retained'] += len(rows)
    out['disconnected'] += len(comps)>1


for i in range(400):
    n = rng.randint(5,10)
    x = nx.gnp_random_graph(n,rng.uniform(.2,.46),seed=rng)
    x.add_edge(0,1)
    g = x.copy()
    g.remove_edge(0,1)
    for e in list(g.edges):
        if rng.random()<.13:
            g.remove_edge(*e)
    incidence(x, set(rng.sample(range(n), rng.randint(2,n-1))))
    ps = nested(x,g,set(range(2,n)),{0},{1})
    if not ps:
        continue
    cycles = list(nx.simple_cycles(x))
    basis = nx.cycle_basis(x)
    for h in range(5):
        corrected(x,g,ps,cycles,basis,h)
    out['nested_hosts'] += 1

# A short omitted path meets a paid contact; the uncorrected functional fails.
x = nx.cycle_graph(15)
x.add_edge(0, 2)
x.add_edge(0, 1)
g = x.copy()
g.remove_edge(0,2)
ps = [({*range(1,14)}, [{0},{14}], 14, {2}, [{0}])]
corrected(x,g,ps,list(nx.simple_cycles(x)),nx.cycle_basis(x),3)
assert out['nested'] and out['shadow_rows'] and out['two_sided']
print(dict(sorted(out.items())))
