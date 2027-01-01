"""Exhaustive small connected carriers. Relabelled binary linear maps."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx
from radial_cycle_check import key, edges, algebra


def words(G,wt):
    rows=[]
    for c in nx.cycle_basis(G):
        x=0
        for e in edges(c):x^=wt[e]
        rows.append(x)
    return rows


def optimum(G,wt,pins):
    es=sorted(key(*e) for e in G.edges)
    k=algebra(words(G,wt))
    if k==0:return [],k
    for d in range(3,len(es)+1):
        out=[]
        for S in combinations(es,d):
            vs=set().union(*S)
            if not pins<=vs or d-len(vs)+1<k:continue
            H=nx.Graph(S)
            if nx.is_connected(H) and algebra(words(H,wt))==k:out.append(H)
        if out:return out,k
    raise AssertionError("Disconnected search")


def segments(H,pins):
    nodes={x for x in H if H.degree(x)!=2}|pins
    if not nodes:nodes.add(min(H))
    done=set()
    out=[]
    for u in sorted(nodes):
        for v in sorted(H[u]):
            if key(u,v) in done:continue
            P=[u,v]
            done.add(key(u,v))
            while P[-1] not in nodes:
                w,=set(H[P[-1]])-{P[-2]}
                done.add(key(w,P[-1]))
                P.append(w)
            out.append(P)
    assert len(done)==H.size()
    return out


def off_ears(G,H):
    V=set(H)
    for x in sorted(V):
        for y in G[x]:
            if y in V and y>x and not H.has_edge(x,y):yield [x,y]
    for C in nx.connected_components(G.subgraph(set(G)-V)):
        hit=sorted({y for x in C for y in G[x] if y in V})
        for u,v in combinations(hit,2):
            X=G.subgraph(set(C)|{u,v}).copy()
            if X.has_edge(u,v):X.remove_edge(u,v)
            for P in nx.all_simple_paths(X,u,v):yield P


def kernel(A,wt):
    rows={}
    for C in nx.cycle_basis(A):
        x=0
        Z=set(edges(C))
        for e in Z:x^=wt[e]
        while x:
            j=x.bit_length()
            if j not in rows:rows[j]=x,Z;break
            v,W=rows[j]
            x^=v
            Z^=W
        if not x:return Z
    raise AssertionError()


def verify(G,H,k,wt,pins,stats):
    stats['optima']+=1
    assert H.size()-len(H)+1==k
    assert all(H.degree(v)>1 or v in pins for v in H)
    seg=segments(H,pins)
    assert len(seg)<=3*(k+len(pins))
    stats['loops']+=sum(P[0]==P[-1] for P in seg)
    stats['parallel']+=len(seg)-len({key(P[0],P[-1]) for P in seg})
    for P in off_ears(G,H):
        l=len(P)-1
        A=H.copy()
        nx.add_path(A,P)
        D=kernel(A,wt)
        assert set(edges(P)[:-1])<=D
        for I in segments(H,pins|{P[0],P[-1]}):
            if key(I[0],I[1]) not in D:continue
            assert len(I)-1<=l
            assert all(key(u,v) in D for u,v in zip(I,I[1:]))
            new=A.copy()
            new.remove_edges_from(zip(I,I[1:]))
            new.remove_nodes_from(I[1:-1])
            assert nx.is_connected(new) and pins<=set(new)
            assert algebra(words(new,wt))==k and new.size()>=H.size()
            stats['preserved']+=1
        for a,b in ((P[0],P[-1]),(P[-1],P[0])):
            for Q in seg:
                if a in Q[l+1:-(l+1)]:
                    assert b in Q and abs(Q.index(a)-Q.index(b))<=l
                    stats['deep departures']+=1
        stats['ears']+=1


def atlas():
    R=Random(119384)
    stats=Counter()
    for G in nx.graph_atlas_g():
        if not 3<=len(G)<=7 or not nx.is_connected(G) or G.size()>10:continue
        if G.size()<len(G):continue
        stats['graphs']+=1
        for trial in range(2):
            pins=set(R.sample(sorted(G),trial))
            t=R.randint(1,3)
            wt={key(u,v):R.randrange(1<<t) for u,v in G.edges()}
            out,k=optimum(G,wt,pins)
            if k==0:continue
            stats['maps']+=1
            for H in out:verify(G,H,k,wt,pins,stats)
    print("Exact minima",dict(sorted(stats.items())))


def subdivided():
    # Subdivisions of three small types, with
    # many path ties. Brute force on the unsubdivided part.
    R=Random(1824)
    stats=Counter()
    for G in [nx.cycle_graph(13),nx.complete_graph(4),nx.complete_bipartite_graph(2,3)]:
        for trial in range(5):
            wt={key(u,v):R.randrange(16) for u,v in G.edges}
            if not algebra(words(G,wt)):continue
            H0,k=optimum(G,wt,set())
            H=H0[0].copy()
            B=H.copy()
            w={}
            z=max(H)+1
            for u,v in list(H.edges):
                H.remove_edge(u,v)
                B.remove_edge(u,v)
                path=[u]+list(range(z,z+12))+[v]
                z+=12
                nx.add_path(H,path)
                nx.add_path(B,path)
                for a,b in zip(path,path[1:]):w[key(a,b)]=0
                w[key(u,path[1])]=wt[key(u,v)]
                for i in [2,6,9]:
                    a,b=path[i],path[i+2]
                    nx.add_path(B,[a,z,b])
                    w[key(a,z)]=w[key(b,z)]=0
                    z+=1
            # Contracting either of two equal paths preserves all images.
            # For the exchange calculation, add each single ear separately.
            verify(B,H,k,w,set(),stats)
    assert stats['deep departures']>0
    print("Subdivided tests",dict(sorted(stats.items())))


if __name__=="__main__":
    atlas()
    subdivided()
