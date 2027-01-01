"""Finite controls for the girth extraction and simultaneous crossing argument."""
from collections import Counter
from itertools import product
import networkx as nx
from radial_cycle_check import edges, key, mask, algebra


def greedy(rows):
    basis={}
    accepted=[]
    for i,row in enumerate(rows):
        while row:
            p=row.bit_length()-1
            if p not in basis:
                basis[p]=row
                accepted.append(i)
                break
            row ^= basis[p]
    return sorted(basis),accepted


def rank(G):
    return G.size()-len(G)+nx.number_connected_components(G)


def high_girth_fixture(G,L):
    H=G.copy()
    for component in list(nx.connected_components(H)):
        if len(component)==1:continue
        assert nx.girth(H.subgraph(component))>L
    H.remove_edges_from(list(nx.bridges(H)))
    H.remove_nodes_from(list(nx.isolates(H)))
    r=rank(G)
    assert rank(H)==r
    if not r:
        assert not len(H)
        return 0
    big={v for v in H if H.degree(v)>2}
    assert len(big)<=2*r and sum(H.degree(v) for v in big)<=6*r
    blocks=[set(B) for B in nx.biconnected_components(H)]
    H.remove_nodes_from(big)
    paths=cycles=0
    for S in nx.connected_components(H):
        if all(H.degree(v)==2 for v in S):cycles+=1
        else:paths+=1
        if len(S)>1:assert any(S<=B for B in blocks)
    assert paths<=3*r and cycles<=r
    return paths+cycles


def atlas():
    stats=Counter()
    for G in nx.graph_atlas_g():
        if len(G)<3 or not nx.is_biconnected(G):continue
        stats['graphs']+=1
        E={key(u,v):i for i,(u,v) in enumerate(G.edges())}
        edge_names=list(E)
        circuits=sorted(nx.simple_cycles(G),key=lambda c:(len(c),c))
        rows=[mask(edges(c),E) for c in circuits]
        _,indices=greedy(rows)
        assert len(indices)==rank(G)
        B=[circuits[i] for i in indices]
        tree=nx.bfs_tree(G,min(G)).to_undirected()
        dist=dict(nx.all_pairs_shortest_path_length(tree))
        for L in range(3,len(G)+1):
            stats['thresholds']+=1
            short=[i for i in indices if len(circuits[i])<=L]
            pivots,_=greedy(rows[i] for i in short)
            H=G.copy()
            H.remove_edges_from(edge_names[p] for p in pivots)
            tau=len(B)-len(short)
            assert rank(H)==tau
            stats['core pieces']+=high_girth_fixture(H,L)
            labels=nx.utils.UnionFind(E)
            for c in circuits:
                if len(c)>L:break
                labels.union(*edges(c))
            for v in G:
                k=len({labels[key(v,u)] for u in G[v]})
                active=0
                for c in B:
                    if len(c)<=L or v not in c:continue
                    i=c.index(v)
                    active+=int(labels[key(v,c[i-1])]!=labels[key(v,c[(i+1)%len(c)])])
                assert k-1<=active
                stats['separate contacts']+=k-1
            for c in circuits:
                if len(c)<=L:continue
                colors=[labels[e] for e in edges(c)]
                if len(set(colors))==1:continue
                # Any simple crossing has a changing site and a long
                # non-tree edge on this very circuit.
                assert any(x!=y for x,y in zip(colors,colors[1:]+colors[:1]))
                assert any(dist[u][v]+1>L for u,v in edges(c))
                stats['crossings']+=1
            assert tau==sum(len(c)>L for c in B)
            assert tau==rank(G)-algebra(row for c,row in zip(circuits,rows) if len(c)<=L)
    print("Greedy cycle space",dict(sorted(stats.items())))


def ring_fixture():
    # Four vertex-disjoint rings. All cycles are internal to a ring.
    G=nx.Graph()
    L,t,r,n=17,2,4,18
    copies=4
    trees=[nx.Graph() for j in range(t)]
    def vertex(i,v):return i*100+v
    def path(i,bits):
        c=[]
        for u in range(n):
            c.append(vertex(i,u))
            if not u%2 and u//2<len(bits) and bits[u//2]:
                c.append(vertex(i,n+u//2))
        return c
    small=[]
    for i in range(copies):
        base=path(i,[0]*(r+t))
        nx.add_cycle(G,base)
        for j in range(r+t):
            a,b,c=[vertex(i,v) for v in (2*j,n+j,2*j+1)]
            G.add_edges_from([(a,b),(b,c)])
            small.append((a,b,c))
        for j,T in enumerate(trees):
            nx.add_cycle(T,base)
            T.remove_edge(vertex(i,2*j),vertex(i,2*j+1))
            for k in range(r+t):T.add_edge(vertex(i,2*k),vertex(i,n+k))
        if i:
            for J in [G]+trees:J.add_edge(vertex(i-1,n-1),vertex(i,n-1))
    E={key(u,v):i for i,(u,v) in enumerate(G.edges())}
    short=[mask(edges(c),E) for c in small]
    assert set(map(len,nx.simple_cycles(G)))=={3}|set(range(n,n+r+t+1))
    assert all(nx.is_tree(T) and set(T)==set(G) for T in trees)
    bases=[]
    stats=Counter()
    for i in range(copies):
        base=mask(edges(path(i,[])),E)
        bases.append(base)
        for bits in product([0,1],repeat=r+t):
            c=path(i,bits)
            assert nx.is_simple_path(G,c) and G.has_edge(c[-1],c[0])
            assert len(c)>L and len(c)&(len(c)-1)
            changed=base^mask(edges(c),E)
            assert algebra(short+[changed])==len(short)
            stats['choices']+=1
            if any(bits[:t]):continue
            for j,T in enumerate(trees):
                x,y=vertex(i,2*j),vertex(i,2*j+1)
                assert key(x,y) in edges(c)
                assert nx.shortest_path_length(T,x,y)+1>L
                stats['fixed witnesses']+=1
    assert algebra(short+bases)==len(short)+copies
    print("Simultaneous switches",dict(sorted(stats.items())),"independent classes",copies)


if __name__=='__main__':
    atlas()
    ring_fixture()
