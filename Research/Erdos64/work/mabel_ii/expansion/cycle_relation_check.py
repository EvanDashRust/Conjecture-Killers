"""Exact edge distances, growth exponents, and negative control for cycle adjacency."""
from fractions import Fraction
from itertools import combinations
from collections import Counter
import networkx as nx

stats = Counter()


def geom(G):
    edges = list(G.edges)
    m = len(edges)
    idx = {frozenset(e): i for i,e in enumerate(edges)}
    table = [[m+1]*m for _ in edges]
    for i in range(m):
        table[i][i] = 0
    cycles = []
    for C in nx.simple_cycles(G):
        row = [idx[frozenset((a,b))] for a,b in zip(C,C[1:]+C[:1])]
        cycles.append((len(C),sum(1<<i for i in row)))
        for i,j in combinations(row,2):
            table[i][j] = table[j][i] = min(len(C),table[i][j])
    pivots = {}
    basis = []
    for l,row in sorted(cycles):
        u = row
        while u:
            b = u.bit_length()
            if b not in pivots:
                pivots[b] = u
                basis.append((l,row))
                break
            u ^= pivots[b]
    assert len(basis)==m-len(G)+1
    B = nx.Graph()
    B.add_nodes_from(range(len(basis)))
    B.add_edges_from((i,j) for i,j in combinations(B,2) if basis[i][1]&basis[j][1])
    assert nx.is_connected(B)
    L = basis[-1][0]
    for i,j in combinations(range(m),2):
        assert table[i][j] <= m
        for k in range(m):
            assert table[i][j] <= table[i][k]+table[k][j]
            stats["metric triangles"] += 1
    for i,j in combinations(range(m),2):
        x = next(a for a,(_,row) in enumerate(basis) if row >> i & 1)
        y = next(a for a,(_,row) in enumerate(basis) if row >> j & 1)
        walk = nx.shortest_path(B,x,y)
        chain = [i]
        for a,b in zip(walk,walk[1:]):
            chain.append((basis[a][1]&basis[b][1]).bit_length()-1)
        chain.append(j)
        assert max(table[u][v] for u,v in zip(chain,chain[1:]))<=L
        for D in range(1,table[i][j]+1):
            k = next(t for t in chain if table[i][t]>=D)
            assert D<=table[i][k]<D+L
            stats["edge distance first crossings"] += 1
    # Try all 3 edge colors assigning monochromatic end vertices.
    from itertools import product
    for labels in product(range(3),repeat=len(G)):
        if 2 not in labels or 1 not in labels:
            continue
        U,V,W = 0,0,0
        for i,(a,b) in enumerate(edges):
            ca,cb = labels[a],labels[b]
            if ca*cb==2:
                break
            if ca+cb==0:
                W |= 1<<i
            elif max(ca,cb)==1:
                U |= 1<<i
            else:
                V |= 1<<i
        else:
            x,y = min(((a,b) for a,(_,C) in enumerate(basis) if C&U
                         for b,(_,D) in enumerate(basis) if D&V),key=lambda ab:nx.shortest_path_length(B,*ab))
            walk = nx.shortest_path(B,x,y)
            assert all(basis[j][1] & ~W == 0 for j in walk[1:-1])
            support = 0
            for j in walk:
                support |= basis[j][1]
            assert support.bit_count()<=2*L+W.bit_count()
            assert any(row&~support==0 and row&U and row&V for _,row in cycles)
            stats["mixed generator chains"] += 1
            if len(walk)>=3:
                stats["nonempty grey middle"] += 1
    stats["2-connected tests"] += 1


def double_tree(h):
    old = nx.Graph()
    root_paths = []
    for j in range(1<<h, 2<<h):
        A, B = (2*j,2*j+1)
        C,D = (-A,-B)
        branches = [j//2]
        while branches[-1]>1:
            branches.append(branches[-1]//2)
        left = [2*i for i in branches]
        right = [i+1 for i in left]
        for part in ([A,C,B],[A,D,B],[A,C,D,B]):
            cyc = left[::-1]+part+right
            nx.add_cycle(old,cyc)
            root_paths.append(cyc)
    assert nx.is_biconnected(old)
    assert set(dict(old.degree).values()) == {3}
    assert set().union(*(set(v) for v in root_paths))==set(old)
    # Replace each old edge by one Petersen module with a unit lead per side.
    unit = nx.petersen_graph()
    unit.remove_edge(0,1)
    options = list(nx.all_simple_paths(unit,0,1))
    assert min(len(p)-1 for p in options)==4
    assert set().union(*(set(p) for p in options)) == set(unit)
    host = nx.Graph()
    replacement = {}
    for k,(u,v) in enumerate(old.edges):
        names = {q:('module',k,q) for q in unit}
        host.add_edges_from((names[a],names[b]) for a,b in unit.edges)
        host.add_edges_from([(u,names[0]),(v,names[1])])
        replacement[u,v] = [[names[t] for t in p] for p in options]
        replacement[v,u] = [p[::-1] for p in replacement[u,v]]
    assert set(dict(host.degree).values())=={3}
    assert nx.is_biconnected(host)
    seen = set()
    for path in root_paths:
        for i in range(len(options)):
            q = []
            for u,v in zip(path,path[1:]+path[:1]):
                q.extend([u]+replacement[u,v][i])
            assert len(set(q))==len(q)<=11*(2*h+4)
            assert 2 in q and 3 in q
            assert set(replacement[2,3][0][j] for j in [0,-1])<=set(q)
            assert all(host.has_edge(a,b) for a,b in zip(q,q[1:]+q[:1]))
            seen.update(q)
            stats["lifted common-lead witnesses"] += 1
    assert seen==set(host)
    stats["double-tree physical sites"] += len(host)


def exponent():
    for i in range(1,2001):
        delta=Fraction(i,8000)
        a=(1-delta)/delta
        q=1+1/(1-delta)
        rho=1/(1+a*(1+1/q))
        r=Fraction(1,2)-delta/16
        assert a*rho<1
        assert rho==delta*q/(q+1-delta)
        assert 1/q<r
        gain=r+rho*((1+1/q)*r-1/q)-Fraction(1,2)
        assert delta/16<gain<Fraction(1,2)
        stats["exponent rows"] += 1


if __name__=="__main__":
    assert __debug__
    for G in nx.graph_atlas_g():
        if 3<=len(G)<=6 and nx.is_biconnected(G):
            geom(G)
    geom(nx.convert_node_labels_to_integers(nx.grid_2d_graph(2,5)))
    assert stats["nonempty grey middle"]>0
    for h in range(1,6):
        double_tree(h)
    exponent()
    for k,v in sorted(stats.items()):
        print(k,v)
    print("PASS. Geometry and arithmetic only. The double trees are negative controls.")
