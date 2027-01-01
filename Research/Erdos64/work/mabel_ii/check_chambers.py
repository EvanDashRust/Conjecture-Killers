"""Small graph checks of the connectivity and chamber arguments."""
from collections import Counter
from itertools import combinations
import networkx as nx
import numpy as np
from check_graphs import three_connected, edge


def sharp(d,m):
    q,r=divmod(m,d)
    J=nx.MultiGraph()
    if 2*r>d:
        J.add_edges_from([(0,1)]*((d-1)//2)+[(1,2),(0,2)]*((d+1)//2))
    else:
        J.add_edges_from([(0,1)]*d)
    for _ in range(q-1):
        a=min(v for v in J if J.degree[v]==d)
        t=[1,d//2,d//2]
        h=list(range(max(J)+1,max(J)+4))
        dest=[x for x,c in zip(h,t) for i in range(c)]
        nex=[y for _,y in J.edges(a)]
        J.remove_node(a)
        J.add_edges_from(zip(nex,dest))
        for j in range(3):
            J.add_edges_from([(h[j-1],h[j-2])]*t[j])
    t=2*J.number_of_edges()
    U={v:[] for v in J}
    F=[]
    for i,(a,b) in enumerate(J.edges()):
        U[a].append(2*i)
        U[b].append(2*i+1)
        F.append((2*i,2*i+1))
    for i in range(t,2*m,2):
        U[min(J)].extend([i,i+1])
        F.append((i,i+1))
    G=nx.Graph()
    G.add_edges_from(F)
    for group in U.values():
        G.add_edges_from(combinations(group,2))
    assert len(G)==2*m and nx.is_perfect_matching(G,F)
    assert nx.node_connectivity(G)>=d
    K=G.copy()
    K.remove_edges_from(F)
    assert {frozenset(w) for w in nx.connected_components(K)}=={
        frozenset(w) for w in U.values()}
    c=0
    for mask in range(1,1<<(len(U)-1)):
        A={v for i,S in enumerate(U.values()) if (mask>>i)&1 for v in S}
        cut=nx.cut_size(G,A)
        assert cut>=d
        c+=cut==d
    assert c==3*q-2+int(2*r>d)
    return c


def multigraphs():
    c=Counter()
    for d in [3,5,7,9]:
        for h in [2,3,4]:
            es=list(combinations(range(h),2))
            cuts=np.array([[int((mask>>x ^ mask>>y)&1) for x,y in es]
                           for mask in range(1,1<<(h-1))],dtype=np.int64)
            radix=d+1
            size=radix**len(es)
            for start in range(0,size,10000):
                N=np.arange(start,min(size,start+10000))[:,None]
                A=(N//(radix**np.arange(len(es))[None,:]))%radix
                C=A@cuts.T
                ok=(C.min(axis=1)>=d)
                C=C[ok]
                M=A[ok].sum(axis=1)
                cnt=(C==d).sum(axis=1)
                b=3*(M//d)-2+(2*(M%d)>d)
                assert (cnt<=b).all()
                c["d_connected"]+=len(M)
                c["tight"]+=int((cnt==b).sum())
                c["candidates"]+=len(N)
        for m in range(d,4*d):
            c["sharp_cuts"]+=sharp(d,m)
            c["sharp_matchings"]+=1
    print("Odd cut bounds",dict(sorted(c.items())),flush=True)


def subsets(Q):
    return [set(s) for r in range(2,len(Q)+1) for s in combinations(Q,r)]


def palettes():
    c=Counter()
    for t in range(2,9):
        Q=set(range(t))
        for a in subsets(sorted(Q)):
            for b in subsets(sorted(Q-a))+[{v} for v in sorted(Q-a)]+[set()]:
                if a&b:
                    continue
                # Supplement the second set by a variable intersection.
                for k in range(len(a)+1):
                    B=b|set(sorted(a)[:k])
                    r=min(len(a),len(B))
                    if r<2:
                        continue
                    J=nx.Graph()
                    J.add_edges_from((x,y) for x in a for y in B if x!=y)
                    if a==B and len(a)==2:
                        assert J.number_of_edges()==1
                        c['same_pair']+=1
                        continue
                    if r==2:
                        # Pick two pairs of size two which differ.
                        u,v=next((u,v) for u in combinations(sorted(a),2)
                                 for v in combinations(sorted(B),2) if u!=v)
                        seq=(list(u)+[next(iter(set(v)-set(u)))]) if set(u)&set(v) else [
                                u[0],v[0],u[1],v[1]]
                    else:
                        X,Y=set(sorted(a)[:r]),set(sorted(B)[:r])
                        seq=[z for p in zip(sorted(X-Y),sorted(Y-X)) for z in p]+sorted(X&Y)
                    assert len(set(seq))==len(seq)>=max(3,r)
                    assert all(J.has_edge(x,y) for x,y in zip(seq,seq[1:]+seq[:1]))
                    c["cycles"]+=1
                    c["size_"+str(len(seq))]+=1
    print("Alternative pairs",dict(sorted(c.items())),flush=True)


def traversals(G,W,h):
    # All edges that actually occur on proper h-to-another-label paths.
    roles={}
    def grow(w,A,E):
        for v in G[w]:
            if v in A:
                continue
            if v in W:
                grow(v,A|{v},E+[edge(w,v)])
            elif w!=h:
                for e in E:
                    roles.setdefault(e,set()).add(v)
    for v in set(G[h])&W:
        grow(v,{h,v},[edge(h,v)])
    return roles


def verify(G,c):
    for k in range(1,len(G)-2):
        for z in combinations(sorted(G),k):
            W=set(z)
            if k>1 and not nx.is_connected(G.subgraph(W)):
                continue
            S=set().union(*(set(G[v]) for v in W))-W
            d=c['connectivity']
            assert len(S)>=min(d,len(G)-k)
            for h in S:
                F=traversals(G,W,h)
                for f in {edge(u,v) for u in W for v in G[u] if v in W or v==h}:
                    L=F[f]
                    assert len(L)>=min(d,len(G)-k)-1
                    c["test"]+=1
                    if len(L)!=2:
                        continue
                    c["two"]+=1
                    if len(S)==3:
                        c["already_exact"]+=1
                        continue
                    # Find the joint by looking at the actual components.
                    assert h not in f
                    ok=[]
                    for x in W:
                        D=nx.node_connected_component(G.subgraph(W-{x}),next(a for a in f if a!=x))
                        neigh=set().union(*(set(G[u]) for u in D))-D
                        if neigh==L|{x} and set(f)<=D|{x}:
                            assert traversals(G,D,x)[f]==L
                            assert nx.has_path(G.subgraph((W-D)|{h}),h,x)
                            ok.append(x)
                    assert ok
                    c["retreated"]+=1
                    c["multiple"]+=len(ok)>1


def chambers():
    c=Counter()
    for G in nx.graph_atlas_g():
        if not three_connected(G):
            continue
        c["graphs"]+=1
        c["connectivity"]=nx.node_connectivity(G)
        verify(G,c)
    del c["connectivity"]
    assert c["retreated"]>0
    print("Atlas through seven vertices",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    multigraphs()
    palettes()
    chambers()
