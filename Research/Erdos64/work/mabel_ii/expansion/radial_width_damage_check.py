"""Physical checks for deleting a transversal and restoring one price cycle."""
from collections import Counter
import random

import networkx as nx

rng=random.Random(2804)
C=Counter()


def clip(n):
    P=list(range(n))
    G=nx.cycle_graph(P)
    ears=[]
    marks=set()
    for i in range(n):
        a,b=rng.sample(P,2)
        x,y,z=(i,0),(i,1),(i,2)
        nx.add_path(G,[a,x,b])
        nx.add_path(G,[a,y,z,b])
        ears.append(([a,x,b],[a,y,z,b]))
        marks.add(rng.choice([a,b,x,y,z]))
    U=set(G)-marks
    H=G.subgraph(U).copy()
    J=H.copy()
    nx.add_cycle(J,P)
    block=next(X for X in nx.biconnected_components(J) if set(P)<=X)
    B=J.subgraph(block)
    for p,q in ears:
        assert nx.is_simple_path(G,p) and nx.is_simple_path(G,q)
        assert not (nx.is_simple_path(B,p) and nx.is_simple_path(B,q))
        C["blocked physical ear pairs"]+=1
    for x in marks&set(B):
        assert x in P and B.degree[x]==2
    C["vertices restored only on the old cycle"]+=len(marks&set(B))
    for W in nx.connected_components(nx.subgraph_view(J,filter_node=lambda u:u not in block)):
        joints=set(nx.node_boundary(J,W))
        assert len(joints)<=1
        assert not marks.intersection(W)
        C["private off-block components"]+=1


def packing():
    for n in range(3,25):
        for _ in range(8):
            # A fractional mixture of two disjoint-path systems from row 0
            # to row 2, then exact integral optimization at its value.
            K=nx.DiGraph()
            for v in range(3*n):
                K.add_edge((v,0),(v,1),capacity=1,weight=1)
                if v<n: K.add_edge("s",(v,0),capacity=1,weight=0)
                if v>=2*n:K.add_edge((v,1),"t",capacity=1,weight=0)
            for _j in range(2):
                a,b,c=[rng.sample(range(n),n) for _k in range(3)]
                for x,y,z in zip(a,b,c):
                    K.add_edge((x,1),(y+n,0),capacity=1,weight=0)
                    K.add_edge((y+n,1),(z+2*n,0),capacity=1,weight=0)
            K.nodes["s"]["demand"]=-n
            K.nodes["t"]["demand"]=n
            val,flow=nx.network_simplex(K)
            assert val==3*n
            assert all(f in (0,1) for es in flow.values() for f in es.values())
            C["integral gate flow mixtures"]+=1


if __name__=="__main__":
    for n in range(5,35):
        for _ in range(5):clip(n)
    packing()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
