"""Geometric, rank and price tests for ratio_frames, low_exits and ring_receivers.
No host in the tests is claimed to be an Erdős–Gyárfás counterexample.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

counts=Counter()
rng=Random(396107)


def key(a,b):return (a,b) if a<b else (b,a)
def edges(P):return {key(a,b) for a,b in zip(P,P[1:])}
def cuts(G,S):return set().union(*(set(G[v]) for v in S))-set(S)


def gap_test(X):
    cycles=[(len(P),edges(P+[P[0]])) for P in nx.simple_cycles(X)]
    for x,y in combinations(X,2):
        paths=list(nx.all_simple_paths(X,x,y))
        L=sorted({len(P)-1 for P in paths})
        for a,b in zip(L,L[1:]):
            if b<=a+1:continue
            A=set().union(*(edges(P) for P in paths if len(P)==a+1 or len(P)<=a))
            F={z for e in A for z in e}
            g=b-a
            for p,C in cycles:
                if p<=g+1 and C&A:assert C<=A
                counts["propagation tests"]+=1
            for P in paths:
                if len(P)!=b+1:continue
                v=P[b//2]
                for u in (x,y):
                    assert nx.shortest_path_length(X,u,v)>=b//2-max(0,a-2)
                if 2*(b//2-max(0,a-2))>a:
                    assert v not in F
                    assert any(C&A and C-A for p,C in cycles)
                    W=next(C for p,C in cycles if C&A and C-A)
                    u=next(s for s in F if len([e for e in W&A if s in e])%2)
                    def parity(C):return sum(u in e for e in C&A)%2
                    assert parity(W) and min(p for p,C in cycles if parity(C))>=g+2
                    counts["nonzero star directions"]+=1
            if b>2*a:
                if b>2*a+1:assert set(map(lambda e:key(*e),X.subgraph(F).edges))==A
                for U in nx.connected_components(X.subgraph(set(X)-F)):
                    ns=cuts(X,U)
                    assert len(ns)>=2
                    for c,d in combinations(ns,2):
                        Y=X.subgraph(U|{c,d}).copy()
                        if Y.has_edge(c,d):Y.remove_edge(c,d)
                        assert nx.shortest_path_length(Y,c,d)>=b-2*a
                        counts["contact pairs"]+=1
            counts["consecutive gaps"]+=1


def sharp():
    for a in range(4,128):
        b=3*a-4
        X=nx.path_graph(b+1)
        X.add_edges_from([(0,2*a-3),(a-1,b)])
        paths=list(nx.all_simple_paths(X,0,b))
        assert {len(P)-1 for P in paths}=={a,b}
        assert set().union(*(set(P) for P in paths if len(P)-1==a))==set(X)
        counts["middle-site controls"]+=1


def frames():
    # Tube of adjacent layers with variable-width complete joins.
    for rep in range(36):
        G=nx.Graph()
        P=[]
        layers=[]
        for j in range(56):
            row=[100*j+k for k in range(1 if j in (0,55) else rng.randint(2,5))]
            G.add_nodes_from(row)
            P.append(row[0])
            if layers:G.add_edges_from(product(layers[-1],row))
            layers.append(row)
        # Deliberately add branches while keeping the global tube biconnected.
        for j in range(12):
            a,b=rng.sample(layers[rng.randrange(1,55)],2)
            nx.add_path(G,[a,9000+j,b])
        assert nx.is_biconnected(G)
        dist=nx.single_source_shortest_path_length(G,P[0])
        chosen=[]
        for start in range(0,48,16):
            frame={v for v in G if start+4<=dist[v]<start+12}
            C=max(nx.biconnected_components(G.subgraph(frame)),key=len)
            assert set(P[start+6:start+10])<=C
            Z=set(P[start:start+16])
            U={v for v in G if start<=dist[v]<start+16}
            B={v for v in U if dist[v] in (start,start+15)}
            H=G.subgraph(U).copy()
            s,t=-1,-2
            H.add_edges_from((s,v) for v in C|Z)
            H.add_edges_from((t,v) for v in B)
            S=nx.minimum_node_cut(H,s,t)
            family=list(nx.node_disjoint_paths(H,s,t))
            assert len(S)==len(family)
            H.remove_nodes_from(S|{s,t})
            R=set(S)
            for W in nx.connected_components(H):
                if W&(C|Z):
                    assert not W&B
                    R.update(W)
            assert (Z|C)<=R
            assert all(G.degree(v)==G.subgraph(R).degree(v) for v in R-S)
            H=G.subgraph(R)
            block=next(W for W in nx.biconnected_components(H) if C<=W)
            J=G.subgraph(block)
            ends=[i for i,v in enumerate(P) if v in J]
            a,b=min(ends),max(ends)
            assert ends==list(range(a,b+1))
            assert nx.shortest_path_length(J,P[a],P[b])==b-a
            assert sum(J.degree(v)<3 for v in J)<=len(S)+sum(G.degree(v)<3 for v in R)
            chosen.append((a,b,nx.shortest_path(J,P[a],P[b])))
            counts["retained frames"]+=1
            counts["cut with end overlap"]+=int(bool(S&C or S&Z))
        R=[]
        pos=0
        for a,b,Q in chosen:
            R+=P[pos:a]+Q
            pos=b+1
        R+=P[pos:]
        assert nx.is_simple_path(G,R)
        counts["compatible frame paths"]+=1


def clusters():
    for _ in range(2400):
        c=rng.randrange(1,9)
        x=rng.randrange(8,32)
        w=rng.randrange(2,30)
        y=x+w+2*c
        bank=set(range(x+c,y-c+1))|{x,y}
        a=rng.randrange(2,8)
        b=rng.randrange(2*a+2,4*a+4)
        v=b+rng.randrange(3,20)
        q=[]
        for i in range(rng.randrange(4,65)):
            if not q:q.append(rng.randrange(1,40))
            else:q.append(q[-1]+rng.randrange(1,w+6))
        groups=[[q[0]]]
        for i,j in zip(q,q[1:]):
            if j-i>w+1:groups.append([])
            groups[-1].append(j)
        old={s+t for s in q for t in bank}
        for J in groups:
            lo,hi=J[0],J[-1]
            assert set(range(lo+x+c,hi+y-c+1))<=old
            m=(lo+c+a-1)//a
            if hi>=m*b+c:
                assert all(i in old for i in range(m*a+x,m*b+y+1))
                counts["price inclusions"]+=1
            else:
                assert hi<=m*v+c
                counts["cluster obstructions"]+=1
            counts["sublist clusters"]+=1
        for k in range(4,14):
            f=rng.randint(0,k-1)
            e=rng.randint(0,1)
            t=k+f-e
            if t<4:continue
            for a0 in range(2,f+1):
                w0=a0+rng.randint(1,20)
                assert t-1>=3 and 0<=f-a0<=t-2
                assert t-1+e-(f-a0)==k+a0-1
                assert -w0-(f-a0)+f<0
                counts["ring shifts"]+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    sharp()
    frames()
    clusters()
    for G in nx.graph_atlas_g():
        if len(G)>=3 and nx.is_biconnected(G):
            gap_test(G)
            counts["atlas graphs"]+=1
    for k,v in sorted(counts.items()):print(k,v)
    print("PASS")
