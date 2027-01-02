"""Controls for deletion, cluster, and the bounded-rank certificate."""
from random import Random
from itertools import combinations
from collections import Counter
import networkx as nx

rng=Random(640045)
cnt=Counter()


def wheel():
    # Fan over a ray, plus a remote small deletion set on a bridge.
    for k in range(8):
        m=600+50*k
        G=nx.path_graph(m+1)
        G.add_edges_from((-1,i) for i in range(m+1))
        nx.add_path(G,[0]+list(range(m+1,m+61)))
        F={-1,m+54}
        Q=[0,-1,m]
        T=1
        r=10*(T+1)
        M=(2*r+1)*(len(F)+len(Q))
        # Diameter two on the full nontrivial block gives bisection one.
        d=nx.shortest_path_length(G.subgraph(set(G)-F),0,m)
        assert d>2*M
        Z=set(Q)
        for z in F:
            if min(nx.shortest_path_length(G,z,x) for x in Z)<=2*r:
                Z.add(z)
        assert Z==set(Q)
        P=nx.shortest_path(G.subgraph(set(G)-(F&Z)),0,m)
        assert len(P)==d+1 and not F.intersection(P)
        Y=Z
        H=G.subgraph(set(G)-Y)
        assert nx.shortest_path_length(H,1,m-1)>= (d+1-2*M)/M
        cnt['long connected punctures']+=1


def certificates():
    for _ in range(110):
        G=nx.gnp_random_graph(14,.24,seed=rng)
        if not nx.is_connected(G):
            continue
        a,b=rng.sample(range(len(G)),2)
        if G.has_edge(a,b):
            continue
        q=min(3,nx.node_connectivity(G,a,b))
        H=nx.Graph()
        def grow(F):
            P=nx.shortest_path(G.subgraph(set(G)-F),a,b)
            nx.add_path(H,P)
            if len(F)<q-1:
                for v in P[1:-1]:
                    grow(F|{v})
        grow(set())
        assert nx.node_connectivity(H,a,b)>=q
        for k in range(q):
            for U in combinations(sorted(set(H)-{a,b}),k):
                assert nx.has_path(H.subgraph(set(H)-set(U)),a,b)
                cnt['surviving connections']+=1
        cnt['fixed rank supports']+=1


def edge_losses():
    for G in nx.graph_atlas_g():
        if not G or not nx.is_connected(G):
            continue
        diam=nx.diameter(G)
        H=G.copy()
        E=rng.sample(sorted(G.edges), min(3,G.size()))
        H.remove_edges_from(E)
        for C in nx.connected_components(H):
            assert nx.diameter(H.subgraph(C))<=(len(E)+1)*(2*diam+1)
            cnt['edge-loss components']+=1


if __name__=='__main__':
    wheel()
    certificates()
    edge_losses()
    for k,v in sorted(cnt.items()):
        print(k,v)
