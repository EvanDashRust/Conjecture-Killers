"""Finite controls for marked-diameter and bounded-deletion round arguments.
Needs NetworkX. These tests are not a census at the order bounds.
"""
import networkx as nx
from itertools import combinations,product
from collections import defaultdict
import random

def incidence(G):
    I=nx.Graph()
    I.add_nodes_from(G)
    blocks={}
    for j,B in enumerate(nx.biconnected_components(G)):
        c=('b',j)
        blocks[c]=set(B)
        I.add_edges_from((c,v) for v in B)
    assert nx.is_forest(I)
    return I,blocks

def orient(I,r):
    par={r:None}
    ch=defaultdict(list)
    for x,y in nx.dfs_edges(I,r):
        par[y]=x
        ch[x].append(y)
    return par,ch

def atlas():
    checked=0; pairs=0
    for G in nx.graph_atlas_g():
        n=len(G)
        if n<3 or n>6 or not nx.is_connected(G) or min(dict(G.degree()).values())<2:continue
        I,blocks=incidence(G)
        allpaths={(x,y):max(nx.all_simple_paths(G,x,y),key=len) for x,y in combinations(G,2)}
        for M in range(1,1<<n):
            marks={u for u in G if M>>u&1}
            if any(G.degree(v)<3 for v in set(G)-marks) or len(marks)<2:continue
            for B in blocks.values():
                assert any(x in marks for x in B) or sum(I.degree(x)>=2 for x in B)>=2 or len(B)>3
            for root in G:
                par,ch=orient(I,root)
                H={}
                best={}
                length={}
                for u in reversed(list(par)):
                    S=set()
                    if u in blocks:S.add(par[u])
                    else:S.add(u)
                    for v in ch[u]:S.update(H[v])
                    H[u]=S
                    best[u]=max((p for (a,b),p in allpaths.items() if {a,b}<=S&marks),key=len,default=[])
                    assert set(best[u])<=S
                    length[u]=max(0,len(best[u])-1)
                for r in range(1,length[root]):
                    for u in H:
                        if length[u]<=r or any(length[v]>r for v in ch[u]):continue
                        x=u if u not in blocks else par[u]
                        J=G.subgraph(H[u])
                        # For the overshoot check one needs actual marks in
                        # the terminal branches. Omit examples failing that
                        # hypothesis independently of their labels.
                        ok=True
                        for v in G:
                            for part in nx.connected_components(nx.subgraph_view(G,filter_node=lambda a:a!=v)):
                                if not part&marks:ok=False;break
                            if not ok:break
                        if not ok:continue
                        a,b=best[u][0],best[u][-1]
                        spine=nx.shortest_path(I,a,b)
                        extra=0;last=False;adj=0
                        for i,c in enumerate(spine):
                            if c not in blocks: continue
                            B=blocks[c]; U=B-{spine[i-1],spine[i+1]}
                            if not U:
                                if last:adj+=1
                                last=True
                            else:
                                last=False
                                if any(G.subgraph(B).degree(t)<3 for t in U):extra+=1
                        assert extra<=2*r+4 and adj<=2*r+4
                        P=(n+1)**2
                        assert max((len(p)-1 for p in allpaths.values() if set(p)<=set(J)),default=0)<=P*(2*length[u]+3)
                        checked+=1
            pairs+=1
    return checked,pairs

def bags(G):
    # Tree of home vertices plus a dummy root.
    R=object()
    J=nx.Graph()
    J.add_node(R)
    B={R:set()}
    I,blocks=incidence(G)
    for C in nx.connected_components(G):
        r=next(iter(C))
        J.add_edge(R,r);B[r]={r}
        par,_=orient(I,r)
        for v in par:
            if v in blocks:
                y=par[v]
                for a,b in nx.dfs_edges(G.subgraph(blocks[v]),y):
                    J.add_edge(a,b)
                    B[b]={a,b} if a==y else B[a]|{b}
    assert nx.is_tree(J)
    assert all(nx.is_connected(J.subgraph([v for v in J if x in B[v]])) for x in G)
    assert all(any({x,y}<=U for U in B.values()) for x,y in G.edges)
    return J,B,R

def partitions(G,targets):
    J,U,r=bags(G)
    par,ch=orient(J,r)
    count=0
    for b in targets:
        if b>=len(G):continue
        T=set();w={}
        for x in reversed(list(par)):
            w[x]=1+sum(w[y] for y in ch[x])
            if w[x]>b:
                w[x]=0
                T.add(x)
        assert len(T)*(b+1)<=len(J)
        X=set().union(*(U[x] for x in T))
        ng=J.subgraph(set(J)-T)
        corners=0
        size=0
        for A in nx.connected_components(ng):
            assert len(A)<=b
            Q=set(nx.node_boundary(J,A))
            assert Q<=T
            if len(Q)>1:corners+=len(Q)
            drop=set().union(*(U[x] for x in Q))
            V=(set(A)&set(G))-X
            assert set(nx.node_boundary(G,V))<=drop
            size+=len(V)
        assert size+len(X)==len(G)
        assert corners<=2*len(T)
        count+=1
    return count

def block_trees():
    tests=0
    for G in nx.graph_atlas_g():
        if len(G)>=2:tests+=partitions(G,[1,2,3,4])
    rng=random.Random(731)
    for _ in range(50):
        g=nx.Graph(); g.add_node(0)
        for i in range(25):
            if rng.randrange(7)==0:g.add_node(len(g))
            u=rng.randrange(len(g))
            n=rng.randrange(1,8)
            L=[u]+list(range(len(g),len(g)+n))
            g.add_edges_from(zip(L,L[1:]))
            if n>1:g.add_edge(L[0],L[-1])
        tests+=partitions(g,[1,2,3,7,17,50])
    return tests

def arithmetic():
    count=0
    for P in [16,25,100,1600,10000]:
        D=(10*(P+2)**3)**(P+3)
        C=10000*(P+2)**4*D**2
        Q=128*C
        i=128*C*(P+1)
        assert 12*C*i*Q+16*C*i*i+4*C*(P+1)*Q < (i*i)*Q
        for t,k in product([1,2,100],[1,3,5,101]):
            q=11*D*P*t+t+2*k*k
            g=30*t+(1+2*P*(P+1))*q
            n=k+t+11*D*t+2*(g+30*t)+3*D*g
            assert n<=C*(t+k*k)
            r=t
            e=f=2*r+4
            a=(P+1)*e+f+2*P**2+2*P+3
            assert P*(a+e)+a+e+f+1<=20*(P+1)**2*(r+P+2)
            count+=1
    return count

if __name__=='__main__':
    print('Deepest tests and marked atlas instances',*atlas())
    print('Home bag partitions',block_trees())
    print('Integer estimates',arithmetic())
