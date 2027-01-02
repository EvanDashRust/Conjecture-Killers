"""Exact finite tests of the Leviathan projections and recursive stem interfaces.
Run with python -B shared_leviathan_check.py using NetworkX.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
import networkx as nx


rng=Random(20270109)
counts=Counter()


def label_edges(H,V):
    return sorted(set().union(*(set(H[i]) for i in V))-
                  {i for i in H if isinstance(i,int)})


def prices(H,V):
    V=set(V)
    L=label_edges(H,V)
    out={}
    for x,y in combinations(L,2):
        paths=list(nx.all_simple_paths(H.subgraph(V|{x,y}),x,y))
        vals=[len(p)-1 for p in paths]
        assert vals and min(vals)>=2
        out[x,y]=out[y,x]=(min(vals),max(vals),paths)
    return L,out


def cid(X,block):
    reps={v:{v} for v in block}
    for comp in nx.connected_components(X.subgraph(set(X)-block)):
        cut=set(nx.node_boundary(X,comp))&block
        assert len(cut)==1
        reps[next(iter(cut))].update(comp)
    return reps


def block_trial(G,H,B,L,P,R):
    children=cid(G,B)
    q=H.subgraph(B)
    direct=defaultdict(set)
    h={}
    for v,V in children.items():
        lies,costs=prices(H,V)
        if not lies:
            continue
        for x in lies:
            direct[x].add(v)
            Q=H.subgraph(V|{x})
            h[v,x]=nx.shortest_path_length(Q,x,v)
        if len(lies)<2:
            continue
        U=set().union(*(set(T[1:-1]) for a,b in combinations(lies,2)
                                  for T in costs[a,b][2]))
        assert nx.is_connected(H.subgraph(U))
        for x in lies:
            assert (set(H[x])&V)<=U
        p=max(c[1] for c in costs.values())
        for x,y in combinations(lies,2):
            assert costs[x,y][1]<=R*costs[x,y][0]
            counts["inherited moderate pairs"]+=1
        if v in U:
            w=v
            stem={v}
        else:
            C=set(nx.node_connected_component(H.subgraph(V-U),v))
            joints=set(nx.node_boundary(H.subgraph(V),C))
            assert len(joints)==1
            w,=joints
            stem=C|{w}
            counts["nonempty label-free stems"]+=1
        base=nx.shortest_path_length(H.subgraph(stem),v,w)
        A=max(h[v,x] for x in lies)
        for x in lies:
            Q=nx.shortest_path(H.subgraph(U|{x}),w,x)
            assert len(Q)-1<=2*p
            assert h[v,x]==base+len(Q)-1
            assert A-2*p<=h[v,x]<=A
            counts["stem attachments at true labels"]+=1
    C=max(map(len,nx.simple_cycles(q)),default=2 if len(B)==2 else 0)
    for x,y in combinations(L,2):
        for v,w in product(direct[x],direct[y]):
            if v==w:
                continue
            dist=nx.shortest_path_length(q,v,w)
            assert P[x,y][0]<=h[v,x]+h[w,y]+dist
            assert P[x,y][1]*2>=C
            assert R*P[x,y][0]*2>=C
            counts["two distinct block projections"]+=1
    for x,y in combinations(L,2):
        if len(direct[x])==1 and direct[x]==direct[y]:
            u=next(iter(direct[x]))
            assert all(set(Q[1:-1])<=children[u] for Q in P[x,y][2])
            counts["sole-projection passages"]+=1
    counts["block splits"]+=1


def graph_trial(G):
    V=set(G)
    H=G.copy()
    for j in range(rng.randint(2,4)):
        x=("label",j)
        for w in rng.sample(sorted(V),rng.randint(1,min(3,len(V)))):
            H.add_edge(x,w)
    L,P=prices(H,V)
    R=max(F(M,d) for d,M,_ in P.values())
    J=nx.Graph()
    for x,y in combinations(L,2):
        d,p,_=P[x,y]
        J.add_edge(x,y,weight=d)
        bar=nx.shortest_path_length(H,x,y)
        assert bar<=d<=R*bar
        counts["restored distances"]+=1
    mst=nx.minimum_spanning_tree(J)
    M=mst.size(weight="weight")
    RT=max(F(P[x,y][1],P[x,y][0]) for x,y in mst.edges)
    for _ in range(3):
        T=nx.minimum_spanning_tree(G)
        for v in L:
            T.add_edge(v,rng.choice(list(H[v])))
        unused=True
        while unused:
            unused=[i for i in T if i in V and T.degree(i)<=1]
            T.remove_nodes_from(unused)
        assert set(v for v in T if T.degree(v)==1)==set(L)
        assert M<=2*T.size()<=2*RT*M
        counts["leaf-tree bounds"]+=1
    for _ in range(5):
        perm=rng.sample(L,len(L))
        S=[]
        blocked=set()
        for x,y in zip(perm[::2],perm[1::2]):
            Q=rng.choice(P[x,y][2])
            if blocked.isdisjoint(Q):
                S.append(Q)
                blocked.update(Q)
        T=nx.Graph()
        T.add_nodes_from(H)
        for Q in S:
            nx.add_path(T,Q)
        for x in set(L)-blocked:
            T.add_edge(x,next(iter(H[x])))
        for a,b in G.edges:
            if not nx.has_path(T,a,b):
                T.add_edge(a,b)
        assert nx.is_tree(T)
        assert sum(len(Q)-1 for Q in S)<=RT*M
        assert all(nx.shortest_path(T,Q[0],Q[-1])==Q for Q in S)
        counts["prescribed matching extensions"]+=1
    for B in nx.biconnected_components(G):
        block_trial(G,H,set(B),L,P,R)


for G in nx.graph_atlas_g():
    if 2<=len(G)<=6 and nx.is_connected(G):
        graph_trial(G)
for n in range(6,23):
    for _ in range(4):
        graph_trial(nx.random_labeled_tree(n,seed=rng))


def reduced_tree(n):
    T=nx.random_labeled_tree(n,seed=rng)
    for v in list(T):
        if T.degree(v)==2:
            a,b=T[v]
            T.remove_node(v)
            T.add_edge(a,b)
    root=next(v for v in T if T.degree(v)==1)
    for a,b in T.edges:
        T[a][b]["weight"]=rng.randint(1,40)
    w=T.size(weight="weight")
    H={root:F(0)}
    A={}
    B=nx.bfs_tree(T,root)
    order=list(nx.topological_sort(B))
    for v in reversed(order[1:]):
        C=list(B.successors(v))
        if not C:
            H[v]=F(0)
        else:
            sums=[T[v][u]["weight"]+H[u] for u in C]
            H[v]=sum(sums)/len(C)
            assert len(C)>=2
            prob=1-F(3,5)**len(C)
            thin=F(1,2)/prob
            assert F(1,2)<=thin<=1 and thin*prob==F(1,2)
            assert F(1,100)*F(2,5)*thin-F(1,2000)>F(1,1000)
            counts["percolation parameters"]+=1
    assert sum(H.values())<=w
    leaves=[v for v in T if T.degree(v)==1]
    for a,b in T.edges:
        for x,y in ((a,b),(b,a)):
            A[x,y]=min(nx.shortest_path_length(T,x,u,weight="weight")
                for u in leaves if u!=x and nx.shortest_path(T,x,u)[1]==y)
    assert sum(A.values())<=5*w
    costs={x:sorted(A[x,y] for y in T[x])[2] if T.degree(x)>1 else 0 for x in T}
    assert sum(T.degree(x)*costs[x] for x in T)<=15*w
    counts["weighted tree sums"]+=1


def vertex_cut():
    n=rng.randint(4,15)
    G=nx.random_labeled_tree(n,seed=rng)
    X=set(G)
    L=set(range(n,2*n))
    for i in L:
        G.add_edge(i,rng.choice(sorted(X)))
    group={i:rng.randrange(4) for i in L}
    sec={i for i in L if rng.random()<0.7}
    pairs=[(i,j) for i in sec for j in L if group[i]!=group[j]]
    if not pairs:
        return
    costs={i:F(rng.randint(1,8),10) for i in G}
    paths=[nx.shortest_path(G,i,j) for i,j in pairs]
    u=min(sum(costs[i] for i in P) for P in paths)
    costs={i:a/u for i,a in costs.items()}
    ds=defaultdict(dict)
    for c in sorted(set(group.values())):
        S=[i for i in sec if group[i]==c]
        if S:
            for v in X:
                ds[v][c]=min(sum(costs[a] for a in nx.shortest_path(G,i,v)) for i in S)
    for v in X:
        for c,b in combinations(ds[v].values(),2):
            assert c+b>=1
        if costs[v]<F(1,8):
            assert sum(a<=F(3,8) for a in ds[v].values())<=1
    for t in [F(j,40) for j in range(5,11)]:
        cut={x for x in G if costs[x]>=F(1,8)}
        cut|={x for x in X if any(a-costs[x]<=t<=a for a in ds[x].values())}
        assert all(not cut.isdisjoint(P) for P in paths)
        counts["rounded-cut paths"]+=len(paths)


def zigzag(k):
    H=nx.Graph()
    A=list(range(k+3))
    B=[("b",j) for j in A]
    nx.add_path(H,A)
    nx.add_path(H,B)
    ends=rng.choice([B[1:k+1],B[1:k+1][::-1]])
    path=A[:2]
    costs=[]
    for i,u in enumerate(ends):
        s=rng.randint(1,9)
        costs.append(s)
        arm=[A[i+1]]+[("i",i,j) for j in range(1,s)]+[u]
        nx.add_path(H,arm)
        if i%2:
            path+=arm[-2::-1]+[A[i+2]]
        else:
            path+=arm[1:]+[ends[i+1]]
    path.append(A[-1])
    assert nx.is_simple_path(H,path) and len(path)>sum(costs)
    counts["physical tree zigzags"]+=1


for n in range(4,36):
    for _ in range(10):
        reduced_tree(n)
for _ in range(200):
    vertex_cut()
    zigzag(2*rng.randint(1,15))
for key in sorted(counts):
    print(key,counts[key])
