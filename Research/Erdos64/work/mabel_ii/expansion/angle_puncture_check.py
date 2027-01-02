"""Connected cluster and actual block checks. Synthetic inputs only."""
from collections import Counter
from random import Random
import networkx as nx

C=Counter()
rng=Random(640925)


def cluster():
    for trial in range(54):
        k=rng.randint(3,12)
        ell=10*k*rng.randint(5,13)
        rail=list(range(ell))
        G=nx.path_graph(ell)
        close=list(range(ell,ell+k))
        t=4
        t1=10*(t+1)
        G.add_edge(0,close[0])
        G.add_edge(ell-1,close[0])
        for x in rail:
            G.add_edge(x,close[(x//9)%k])
        for z in close[1:]:
            G.add_edge(z,close[0])
        far=list(range(ell+k,ell+k+3*t1))
        nx.add_path(G,[close[0]]+far)
        Z=set(close+[far[-1]])
        graph=nx.Graph()
        graph.add_nodes_from(Z)
        for z in Z:
            d=nx.single_source_shortest_path_length(G,z,cutoff=2*t1)
            graph.add_edges_from((z,q) for q in Z if q in d and q!=z)
        here=nx.node_connected_component(graph,close[0])
        assert here==set(close) and Z-here
        F=G.subgraph(set(G)-here)
        assert nx.shortest_path_length(F,0,ell-1)==ell-1
        Y=set(here)
        for z,v in nx.dfs_edges(graph,close[0]):
            Y.update(nx.shortest_path(G,z,v))
        assert len(Y)<=1+2*t1*(len(Z)-1)
        assert nx.is_connected(G.subgraph(Y))
        # Extra hits check the same segment rule on an enlarged connector.
        Y.update(rng.sample(rail,k))
        assert nx.is_connected(G.subgraph(Y))
        H=G.subgraph(set(G)-Y)
        runs=[]
        for x in rail:
            if x in Y:
                continue
            if not runs or x!=runs[-1][-1]+1:
                runs.append([])
            runs[-1].append(x)
        for p in runs:
            assert nx.shortest_path_length(H,p[0],p[-1])==len(p)-1
            assert all(set(G[x])&Y for x in [p[0],p[-1]])
            C['surviving segment checks']+=1
        assert max(map(len,runs))*(k+1)>=ell-k
        C['disconnected clusters']+=1


def joints():
    for G in nx.graph_atlas_g():
        if len(G)<3 or not nx.is_biconnected(G):
            continue
        for _ in range(8):
            U={rng.choice(list(G))}
            for j in range(rng.randint(1,len(G)-2)):
                U.add(rng.choice(sorted(nx.node_boundary(G,U))))
            Z=set(nx.node_boundary(G,U))
            F=G.subgraph(U|Z)
            for z in sorted(Z):
                feet=sorted(set(F[z])&U)
                if len(feet)<2:
                    continue
                p=nx.shortest_path(F.subgraph(U),feet[0],feet[-1])
                block=next(B for B in nx.biconnected_components(F) if {z,*p}<=B)
                labels=block&Z
                charged=set(labels)
                for part in nx.connected_components(F.subgraph(set(F)-block)):
                    contact=set(nx.node_boundary(F,part))
                    assert len(contact)==1 and Z&part
                    charged.update(contact)
                    C['off-block joint payments']+=1
                assert len(charged)<=len(Z)
                assert nx.shortest_path_length(G.subgraph(block-labels),p[0],p[-1])==len(p)-1
                assert all(set(G[x])<=block for x in block-charged)
                C['full stars and actual geodesic in block']+=1
                break


if __name__=='__main__':
    cluster()
    joints()
    for k in sorted(C):
        print(k,C[k])
