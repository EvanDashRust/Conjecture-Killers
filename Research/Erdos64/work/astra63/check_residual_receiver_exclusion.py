"""Finite controls on the pinned-prefix and sink-component arguments.

Logical examples are deliberately arbitrary. They need not be actual dyadic-free
expansions. The tests check the finite routing identities, the charging formulas
and the discrete height identities. They do not certify the limiting estimates.
"""

from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(64091231)
count = Counter()


def unordered(u,v):
    return (min(u,v),max(u,v))


def edges(P):
    return {unordered(u,v) for u,v in zip(P,P[1:])}


def graph(P,Q,n,p):
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(edges(P)|edges(Q))
    G.add_edges_from(e for e in combinations(range(n),2) if rng.random()<p)
    return G


def tiny_graph(G,P,Q,d):
    H=G.copy()
    H.remove_edges_from(edges(P)|edges(Q))
    D=nx.DiGraph()
    terminals=set(P+Q)
    for A in [P,Q]:
        D.add_nodes_from(A[1:])
        for i in range(1,len(A)):
            for k in range(1,i):
                D.add_edge(A[i],A[k])
    for B in [P,Q]:
        for a,x in enumerate(B[:-1]):
            dist={x:0}
            q=[x]
            while q:
                t=q.pop()
                if dist[t]>=d:continue
                for u in H.neighbors(t):
                    if dist.get(u,nx_infty)>dist[t]+1:
                        dist[u]=dist[t]+1
                        if u not in terminals:q.append(u)
            for b in set(P[1:]+Q[1:]) & set(dist):
                if x!=b:
                    for i in range(a+1,len(B)):
                        D.add_edge(B[i],b)
    return D


nx_infty=10**9


def height_network(G,P,Q,j):
    # One saturated rail P and a boundary source Q[:j].
    D=nx.DiGraph()
    D.add_node(-1)
    for v in set(G)-set(Q):
        D.add_nodes_from([2*v,2*v+1])
        if v in P:
            D.add_edge(2*v+1,2*v,weight=0)
        else:
            D.add_edge(2*v,2*v+1,weight=0)
    for u,v in zip(P,P[1:]):
        D.add_edge(2*v,2*u+1,weight=0)
    for u,v in G.edges():
        if unordered(u,v) in edges(P)|edges(Q):continue
        if u in Q and v in Q:continue
        if u in Q or v in Q:
            if v in Q:u,v=v,u
            if u in Q[:j]:
                D.add_edge(-1,2*v,weight=1,source=u)
        else:
            D.add_edge(2*u+1,2*v,weight=1)
            D.add_edge(2*v+1,2*u,weight=1)
    d,path=nx.single_source_dijkstra(D,-1)
    h=[d.get(2*x,nx_infty) for x in P]+[nx_infty]
    for i,x in enumerate(P):
        assert h[i]<=h[i+1] and d.get(2*x+1,nx_infty)==h[i+1]
    for u,v in G.edges():
        if u in Q or v in Q:continue
        assert d.get(2*v,nx_infty)<=1+d.get(2*u+1,nx_infty)
        assert d.get(2*u,nx_infty)<=1+d.get(2*v+1,nx_infty)
    return D,d,h,path


def directed_chords(D,path,P):
    R=[]
    buf=[]
    for a,b in zip(path,path[1:]):
        info=D[a][b]
        if not info['weight']:continue
        if not buf:
            buf.append(info['source'] if a==-1 else a//2)
        buf.append(b//2)
        if b//2 in P:
            R.append(buf)
            buf=[]
    assert not buf
    return R


def verify(P,Q,F):
    M=nx.Graph()
    M.add_edges_from(F)
    assert not nx.cycle_basis(M)
    assert nx.number_connected_components(M)==2
    assert sorted(v for v in M if M.degree(v)==1)==sorted([P[0],P[-1],Q[0],Q[-1]])
    assert max(dict(M.degree()).values())==2
    assert not nx.has_path(M,P[0],Q[0])


def chain_tests(P,Q,R,j,i,h,price):
    a=[None]+[P.index(r[0]) for r in R[1:]]
    b=[P.index(r[-1]) for r in R]
    base=Q.index(R[0][0])
    assert base<j and b[-1]>=i
    if len(R)>1:assert b[-2]<i
    for t in range(1,len(R)):
        assert a[t]<b[t-1]<b[t]
        if t>=2:assert b[t-2]<=a[t]
        assert h[a[t]+1]==h[b[t-1]]
        if t>=2 and b[t-2]==a[t]:count['endpoint equalities']+=1
    assert sum(len(r)-1 for r in R)==h[i]
    interior=[u for r in R for u in r[1:-1]]
    assert len(set(interior))==len(interior)
    assert not set(interior)&set(P+Q)
    count['longest chain']=max(count['longest chain'],len(R))
    count['priced chains']+=1
    # Degree and disjointness after exiting from an internal site.
    Qfixed=edges(Q[:base+1])|edges(Q[j:])
    for t in range(len(R)):
        use=edges(P)|Qfixed
        for u in range(t):
            use|=edges(R[u])
            use-=edges(P[a[u+1]:b[u]+1])
        for m in range(1,len(R[t])-1):
            F=use|edges(R[t][:m+1])|edges([R[t][m],-2,Q[j]])
            verify(P,Q,F)
            count['internal departures']+=1
    def cost(T):
        return sum(price[x] for x in edges(T))
    local=[0]+[cost(P[a[u]:b[u]+1])-cost(R[u]) for u in range(1,len(R))]
    C=cost(P)+sum(price[x] for x in Qfixed)+cost(R[0])-cost(P[:b[0]+1])
    for x in range(i):
        t=next(t for t in range(len(b)) if b[t]>x)
        F=edges(P)|Qfixed|edges([P[x],-2,Q[j]])
        for u in range(t+1):
            F|=edges(R[u])
            F-=edges(P[(x if u==t else a[u+1]):b[u]+1])
        for mask in range(1<<max(0,len(R)-t-2)):
            if mask & (mask<<1):continue
            optional=[q for q in range(t+2,len(R)) if mask>>(q-t-2)&1]
            E=F.copy()
            for q in optional:
                E-=edges(P[a[q]:b[q]+1])
                E|=edges(R[q])
            verify(P,Q,E)
            expected=C+cost(P[:x+1])+2-sum(local[:t+1])-sum(local[q] for q in optional)
            assert sum(price.get(edge,1) for edge in E)==expected
            count['suffix trials']+=1
            if optional:count['nonempty suffix trials']+=1


def test_instance(G,P,Q):
    threshold=rng.randint(1,4)
    F=tiny_graph(G,P,Q,threshold)
    prices={unordered(u,v):rng.randint(1,17) for u,v in G.edges()}
    # Directed closure in the two positive-input chains.
    parts=list(nx.strongly_connected_components(F))
    for comp in parts:
        if any(t not in comp for u in comp for t in F.successors(u)):continue
        i=max([0]+[k for k in range(len(P)) if P[k] in comp])
        j=max([0]+[k for k in range(len(Q)) if Q[k] in comp])
        assert comp==set(P[1:i+1]+Q[1:j+1])
        A=set(P[:i]+Q[:j]);B=set(P[i+1:]+Q[j+1:])
        H=nx.restricted_view(G,[P[i],Q[j]],[])
        reach=nx.multi_source_dijkstra_path_length(H,A,cutoff=threshold,weight=None)
        assert not B.intersection(reach)
        if i*j:
            for T,U,k,l in [(P,Q,i,j),(Q,P,j,i)]:
                D,d,h,path=height_network(G,T,U,l)
                assert h[0]<=threshold and h[k]<nx_infty
                assert all(h[t+1]-h[t]<=threshold for t in range(k))
                count['sink arrival bounds']+=1
        count['closed prefixes']+=1
    for T,U in [(P,Q),(Q,P)]:
        j=rng.randrange(1,len(U))
        D,d,h,path=height_network(G,T,U,j)
        for i in range(1,len(T)):
            if h[i]>=nx_infty:continue
            R=directed_chords(D,path[2*T[i]],T)
            chain_tests(T,U,R,j,i,h,prices)
    count['graphs']+=1


def runs():
    for _ in range(1800):
        p=rng.randrange(3,13)
        q=rng.randrange(3,8)
        P=list(range(p));Q=list(range(p,p+q))
        G=graph(P,Q,p+q+rng.randrange(1,10),rng.uniform(.035,.21))
        test_instance(G,P,Q)
    # Long chains, including repeated endpoints of alternate intervals.
    for length in range(3,11):
        P=list(range(length+3))
        Q=list(range(len(P),len(P)+3))
        G=nx.Graph()
        G.add_edges_from(edges(P)|edges(Q))
        paths=[[Q[0],P[1]]]+[[P[t-1],P[t+1]] for t in range(1,length+1)]
        k=len(P)+len(Q)
        for a,b in paths:
            G.add_edges_from(edges([a,k,b]));k+=1
        test_instance(G,P,Q)
    for key in sorted(count):print(key, count[key])


if __name__=='__main__':runs()
