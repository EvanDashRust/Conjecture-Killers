"""Check Menger repairs and common-deletion balls at activated returns."""
from collections import Counter
import random
import networkx as nx

C=Counter()
rng=random.Random(20103)


def local():
    for n in range(3,17):
        for _ in range(40):
            x,a,c=0,n-1,n
            H=nx.path_graph(n+5)
            H.remove_edge(a,c)
            H.add_edge(c,n+1)
            for v in range(n+5):
                for w in range(v):
                    if rng.random()<.14:H.add_edge(v,w)
            A={a,c}
            P={x,n+2,n+4}
            J=nx.path_graph(n)
            for b in range(n):
                G=nx.subgraph_view(H,filter_node=lambda v:v!=b)
                trial=[]
                for u in A-{b}:
                    for v in P-{b}:
                        if nx.has_path(G,u,v):
                            trial.append(nx.shortest_path(G,u,v))
                route=min(trial,key=len)
                if route[0]==a:C["repairs starting on the earlier side"]+=1
                nx.add_path(J,route)
            J.add_edges_from(("s",u) for u in A)
            J.add_edges_from(("t",p) for p in P)
            links=list(nx.node_disjoint_paths(J,"s","t"))
            assert len(links)==2
            C["two surviving contacts"]+=1


def shared():
    for t in range(1,18):
        P=list(range(8*t))
        X=nx.path_graph(P)
        Y={"y"}
        X.add_edge("y",P[0])
        X.add_edge("y",P[-1])
        systems=[]
        for i in range(t):
            x=8*i+3
            p,a,c=(i,"p"),(i,"a"),(i,"c")
            U={(i,"u"),(i,"v")}
            nx.add_path(X,[x,p,a,(i,"u"),c,"y"])
            nx.add_path(X,[a,(i,"v"),(i,"u")])
            n=rng.randrange(40,80)
            nx.add_path(X,[c]+[(i,j) for j in range(1,n)]+[x+1])
            bad=U|{a,"y"}
            Y|=bad
            systems.append((c,bad,n,x+1))
        common=nx.subgraph_view(X,filter_node=lambda v:v not in Y)
        claimed=set()
        for c,bad,n,q in systems:
            own=nx.subgraph_view(X,filter_node=lambda v:v not in bad)
            assert nx.shortest_path_length(own,c,q)==n
            old=set(nx.single_source_shortest_path_length(own,c,cutoff=n//5))
            new=set(nx.single_source_shortest_path_length(common,c,cutoff=n//5))
            assert new==old
            assert claimed.isdisjoint(old)
            claimed|=old
            C["common surviving balls"]+=1


if __name__=="__main__":
    local()
    shared()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
