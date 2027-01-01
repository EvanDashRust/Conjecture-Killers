"""Physical layer cuts, exact two-door prices and passage test ranks."""
from collections import Counter,defaultdict
from itertools import combinations
import networkx as nx
from radial_cycle_check import edges,key,mask,algebra
from check_basis_moment import greedy


def cap(G,S,tokens):
    A=G.subgraph(S)
    B=G.subgraph(set(G)-S)
    assert nx.is_connected(A) and nx.is_connected(B)
    ts=sorted((x,y) if x in S else (y,x) for x,y in tokens)
    sides=[]
    for H,i in [(A,0),(B,1)]:
        d=dict(nx.all_pairs_shortest_path_length(H))
        J=nx.Graph()
        J.add_nodes_from(ts)
        for e,f in combinations(ts,2):
            J.add_edge(e,f,weight=2+d[e[i]][f[i]])
        T=nx.minimum_spanning_tree(J)
        costs=sorted(w for a,b,w in T.edges.data("weight"))
        sides.append(costs)
    longest=0
    for (u,v),(x,y) in combinations(ts,2):
        p=nx.shortest_path(A,u,x)
        q=nx.shortest_path(B,y,v)
        C=p+q
        assert len(C)>=3 and len(set(C))==len(C)
        assert all(G.has_edge(i,j) for i,j in edges(C))
        assert sum((i in S)^(j in S) for i,j in edges(C))==2
        longest=max(longest,len(C))
    assert longest<=sum(map(sum,sides))
    return sides,longest


def layer(G,B,stats):
    for root in G:
        dist=nx.single_source_shortest_path_length(G,root)
        hit=Counter()
        msts=[[],[]]
        for i in range(1,max(dist.values())+1):
            upper=G.subgraph({x for x in G if dist[x]>=i})
            for S in nx.connected_components(upper):
                T={key(u,v) for u,v in nx.edge_boundary(G,S)}
                assert len(T)>=2
                assert all({dist[u],dist[v]}=={i-1,i} for u,v in T)
                prices=[]
                for j,C in enumerate(B):
                    n=len(T&set(C))
                    if not n:continue
                    assert n%2==0
                    prices.append(len(C))
                    hit[j]+=1
                sides,lam=cap(G,S,T)
                for role,X in enumerate(sides):
                    assert len(X)==len(T)-1
                    assert len(X)<=len(prices)
                    assert all(x<=y for x,y in zip(X[::-1],sorted(prices,reverse=True)))
                    msts[role].extend(X)
                if len(T)<=3:
                    assert lam<=sum(prices)
                stats['bonds']+=1
                stats['pairs']+=len(T)*(len(T)-1)//2
                stats['small bonds']+=len(T)<=3
        for j,h in hit.items():assert 2*h<=len(B[j])
        for costs in msts:
            assert 2*len(costs)>=len(G)-1
            for s in [1,2,3]:
                assert 2*sum(w**s for w in costs)<=sum(len(C)**(s+1) for C in B)
        stats['roots']+=1


def charges(G,B,stats):
    V=set(G)
    data={}
    for n in range(1,len(G)-2):
        for chosen in combinations(sorted(V),n):
            S=frozenset(chosen)
            ports=set(nx.node_boundary(G,S))
            if len(ports)!=2 or not nx.is_connected(G.subgraph(S)):continue
            x,y=sorted(ports)
            d=nx.shortest_path_length(G.subgraph(S|ports),x,y)
            X=G.subgraph(S|ports).copy()
            if X.has_edge(x,y):X.remove_edge(x,y)
            approach=nx.shortest_path_length(X,x,y)
            ret=nx.shortest_path_length(G.subgraph(V-S),x,y)
            assert d<=approach
            words=[]
            for z in (x,y):
                words.append(sum(((sum(z in e and (e[0] in S or e[1] in S)
                                  for e in C))%2)<<j for j,C in enumerate(B)))
            assert words[0]==words[1]!=0
            assert min(len(C) for j,C in enumerate(B) if words[0]>>j&1)>=approach+ret
            data[S]=words[0],approach+ret,ports
    stats['two-contact sides']+=len(data)
    for rev in [False,True]:
        A=[]
        for S in sorted(data,key=lambda x:(len(x),sorted(x)),reverse=rev):
            if all(U.issubset(S) or S.issubset(U) or not S&U for U in A):
                A.append(S)
        if not A:continue
        r=algebra(data[S][0] for S in A)
        columns=[sum(((data[S][0]>>j)&1)<<i for i,S in enumerate(A))
                 for j in range(len(B))]
        chosen=greedy(columns)[1]
        assert r==len(chosen)
        kept=set().union(*(set(B[j]) for j in chosen))
        sites={x for e in kept for x in e}
        assert len(A)<=2*len(sites)
        for S in A:
            assert sites&S and data[S][2]<=sites
        stats['laminar tests']+=1
        for S in A:
            chain=sorted([T for T in A if S<=T],key=len)
            work=set()
            for U,W in zip(chain,chain[1:]):
                x=min(data[U][2]&(W-U))
                assert x not in work and x in sites
                work.add(x)
            work.add(min(S&sites))
            assert len(work)==len(chain)
            for s in [1,2]:
                assert sum(data[T][1]**s for T in chain[:-1])<=sum(
                    len(B[j])**(s+1) for j in chosen)
    groups=defaultdict(set)
    for u,v in G.edges:
        word=sum((key(u,v) in set(C))<<j for j,C in enumerate(B))
        assert word
        groups[word].add(key(u,v))
    for D in groups.values():
        K=G.copy()
        K.remove_edges_from(D)
        assert nx.number_connected_components(K)==len(D)
        stats['series classes']+=1
    assert sum(len(D)**2 for D in groups.values())<=sum(len(C)**2 for C in B)


def main():
    stats=Counter()
    for G in nx.graph_atlas_g():
        if len(G)<3 or not nx.is_biconnected(G):continue
        E={key(*e):i for i,e in enumerate(G.edges())}
        C=sorted((edges(c) for c in nx.simple_cycles(G)),key=lambda t:(len(t),t))
        B=[C[i] for i in greedy(mask(c,E) for c in C)[1]]
        layer(G,B,stats)
        charges(G,B,stats)
        stats['graphs']+=1
    print("All layer cuts",dict(sorted(stats.items())))


if __name__=="__main__":main()
