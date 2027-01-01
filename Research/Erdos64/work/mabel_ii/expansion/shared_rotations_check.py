"""Fixed trees, selected sections, and a sparse-degree negative control."""
from collections import Counter
from itertools import combinations, product
from random import Random

import networkx as nx

R = Random(222436)
COUNT = Counter()


def edge(x,y):
    return (min(x,y),max(x,y))


def along(p):
    return {edge(x,y) for x,y in zip(p,p[1:])}


def parity(g,chosen):
    # The unique odd cuts of a tree, tested against every leaf choice.
    root = next(iter(g))
    parent = {x:y for y,x in nx.bfs_edges(g,root)}
    selected = set()
    for t in chosen:
        while t!=root:
            selected.symmetric_difference_update([edge(t,parent[t])])
            t = parent[t]
    used = Counter(x for e in selected for x in e)
    assert max(used.values(),default=0)<=2
    assert {x for x in used if used[x]==1} == set(chosen)
    return selected


def extend(g,y,paths):
    T = set(g[y])
    F = g.subgraph(set(g)-{y})
    remaining = list(paths)
    assert len(paths)>=2
    choices = []
    for p,q in combinations(remaining,2):
        for a in p:
            for b in q:
                l = nx.shortest_path(F,a,b)
                choices.append((len(l),l,p,q))
    cost,link,a,b = min(choices)
    tree = nx.Graph()
    nx.add_path(tree,link)
    nx.add_path(tree,a)
    nx.add_path(tree,b)
    remaining.remove(a)
    remaining.remove(b)
    assert len(set(tree)&T)>=4
    while len(tree)<len(F):
        assert nx.is_tree(tree)
        assert all(tree.degree(t)+(t in T)<=3 for t in tree)
        opts = [(x,v) for x in tree for v in F[x] if v not in tree
                and tree.degree(x)+(x in T)<3]
        assert opts
        x,v = R.choice(sorted(opts))
        tree.add_edge(x,v)
        for p in remaining:
            if v in p:
                nx.add_path(tree,p)
                remaining.remove(p)
                COUNT["forced first hits"] += 1
                break
    assert not remaining and nx.is_tree(tree)
    assert all(along(p) <= {edge(x,t) for x,t in tree.edges} for p in paths)
    for x in T:
        tree.add_edge(x,x+len(g))
    assert max(dict(tree.degree()).values())<=3
    COUNT["extensions"] += 1


def extensions():
    # Wheel graphs are hereditarily minimal in the full-degree class.
    for n in range(5,22):
        g = nx.wheel_graph(n)
        for _ in range(8):
            pts = list(range(1,n))
            j = R.randrange(len(pts))
            pts = pts[j:]+pts[:j]
            paths = [pts[i:i+2] for i in range(0,len(pts)-1,2)]
            extend(g,0,paths)
    # In a connected cubic host the hereditary degree property also holds.
    for _ in range(100):
        g = nx.random_regular_graph(3,20, seed=R.randrange(10**5))
        # Add one y adjacent to separate subdivision sites of edges, so
        # all ordinary sites are cubic. Every boundary of an ordinary
        # tree remains extendible until it spans.
        if not nx.is_connected(g):
            continue
        ends = R.sample(sorted(g.edges),6)
        for i,(x,y) in enumerate(ends):
            g.remove_edge(x,y)
            nx.add_path(g,[x,20+i,y])
            g.add_edge(26,20+i)
        h = g.copy()
        h.remove_node(26)
        paths = []
        feet = set(range(20,26))
        while len(feet)>=2:
            candidates = [(len(p),p) for x,y in combinations(feet,2)
                          if nx.has_path(h,x,y) for p in [nx.shortest_path(h,x,y)]]
            if not candidates:
                break
            _,p = min(candidates)
            assert not (set(p[1:-1])&feet)
            feet -= set(p)
            h.remove_nodes_from(p)
            paths.append(p)
        if len(paths)>=2:
            extend(g,26,paths)


def canopy(h):
    # One center and a binary tree, length-16 edges and new leaf arms
    # with all prices 6, 7 and 8. All cycles in the base are triangles.
    b = nx.balanced_tree(2,h)
    ordinary = nx.Graph()
    high = nx.Graph()
    q = len(b)
    for u,v in b.edges:
        path = [u,*range(q,q+15),v]
        nx.add_path(ordinary,path)
        nx.add_path(high,path)
        q += 15
    terminals, gates = [], []
    for j,x in enumerate(v for v in b if b.degree(v)==1):
        leaf = [x,*range(q,q+5)]
        nx.add_path(ordinary,leaf)
        nx.add_path(high,leaf+[-1])
        for i in (1,5):
            nx.add_path(high,[leaf[i-1],q+4+i,leaf[i]])
            ordinary.remove_edge(leaf[i-1],leaf[i])
            nx.add_path(ordinary,[leaf[i-1],q+4+i,leaf[i]])
        if j%2==0:
            gates.append(edge(leaf[0],q+5))
        q += 10
        terminals.append(leaf[-1])
    for x in terminals:
        assert high.degree(x)==3
        ordinary.add_edge(x,-x-2)
    assert nx.is_tree(ordinary) and max(dict(ordinary.degree()).values())<=3
    counts = Counter(len(c) for c in nx.simple_cycles(high))
    assert all(k&(k-1) for k in counts)
    assert set(counts)=={3}|{32*j+s for j in range(1,h+1) for s in range(12,17)}
    leaves = [-x-2 for x in terminals]
    selected = [nx.shortest_path(ordinary,a,b) for a,b in zip(leaves[::2],leaves[1::2])]
    assert len(set().union(*map(set,selected))) == sum(map(len,selected))
    assert all(along(p)&set(gates)=={e} for p,e in zip(selected,gates))
    cuts = ordinary.copy()
    cuts.remove_edges_from(gates)
    parts = list(nx.connected_components(cuts))
    J = nx.Graph()
    ix = {v:i for i,V in enumerate(parts) for v in V}
    special = []
    for V in parts:
        special.append(min(set(leaves)&V))
    for x,y in gates:
        J.add_edge(ix[x],ix[y])
    assert nx.is_tree(J)
    for row in product([0,1],repeat=len(gates)):
        Q = {e for e,k in zip(gates,row) if k}
        odd = Counter(ix[x] for e in Q for x in e)
        keep = {special[i] for i,t in odd.items() if t%2}
        assert parity(ordinary,keep)&set(gates)==Q
        COUNT["independent gate masks"] += 1
    if len(gates)%2 == 0:
        masks = set()
        for pick in product([0,1],repeat=len(gates)):
            keep = {leaves[2*i+t] for i,t in enumerate(pick)}
            masks.add(frozenset(parity(ordinary,keep)&set(gates)))
        assert len(masks)==2**len(gates)
        COUNT["single endpoint masks"] += len(masks)
    print("height",h,"order",len(high),"spokes",len(leaves),"cycle lengths",sorted(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    extensions()
    for h in (2,3,4):
        canopy(h)
    for k,v in sorted(COUNT.items()):
        print(k,v)
    print("Forced inclusions and all designated tree-cut masks passed")
