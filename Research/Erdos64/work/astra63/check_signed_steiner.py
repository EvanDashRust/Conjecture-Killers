"""Local controls for signed_steiner.md. Requires NetworkX."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

R=Random(85947)
C=Counter()


def opt(G,A):
    others=list(set(G)-set(A))
    for m in range(len(others)+1):
        for S in combinations(others,m):
            H=G.subgraph(set(A)|set(S))
            if nx.is_connected(H):
                return nx.minimum_spanning_tree(H)
    raise AssertionError("disconnected")


def pieces(T,A):
    nodes=set(A)|{x for x in T if T.degree(x)!=2}
    for x in sorted(nodes):
        for y in T[x]:
            w=[x,y]
            while w[-1] not in nodes:
                w.append(next(u for u in T[w[-1]] if u!=w[-2]))
            if w[-1]>x:
                yield w


for _ in range(700):
    n=R.randrange(4,12)
    G=nx.random_labeled_tree(n,seed=R.randrange(1000000))
    for i in range(R.randrange(n)):
        G.add_edge(*R.sample(range(n),2))
    A=set(R.sample(range(n),R.randrange(2,n)))
    T=opt(G,A)
    paths=list(pieces(T,A))
    assert sum(len(P)-1 for P in paths)==T.size()
    for x,y in combinations(T,2):
        H=G.subgraph((set(G)-set(T))|{x,y})
        if not nx.has_path(H,x,y):
            continue
        d=nx.shortest_path_length(H,x,y)
        cycle=list(nx.utils.pairwise(nx.shortest_path(T,x,y)))
        for P in paths:
            common=sum(a in P and b in P for a,b in cycle)
            assert common<=d
            C["replacement checks"]+=1
        C["departures"]+=1
    C["minimum trees"]+=1

for _ in range(120):
    # Long segments with extra returns no shorter than the true tree route.
    r=R.randrange(5,11)
    X=nx.random_labeled_tree(R.randint(4,8),seed=R.randrange(1000000))
    T=nx.Graph()
    T.add_nodes_from(X)
    for a,b in X.edges():
        seq=[a,*range(len(T),len(T)+R.randrange(10*r,14*r)),b]
        nx.add_path(T,seq)
    G=T.copy()
    paths=list(pieces(T,set(X)))
    for trial in range(13):
        P=R.choice(paths)
        x,y=R.sample(P,2)
        l=abs(P.index(y)-P.index(x))+R.randint(0,3)
        if l>=2:
            nx.add_path(G,[x,*range(len(G),len(G)+l-1),y])
    for a in R.sample(list(T),len(T)//5):
        G.add_edge(a,len(G))
    used=set()
    for P in paths:
        I=P[2*r:-2*r]
        sources=P[3*r:-3*r]
        H=G.subgraph((set(G)-set(T))|set(sources))
        dist=nx.multi_source_dijkstra_path_length(H,sources,cutoff=r//2,weight=None)
        core=set(dist)-set(T)
        assert not core&used
        used.update(core)
        j=min(range(1,r//2),key=lambda j:sum(d==j for d in dist.values()))
        K=G.subgraph(set(I)|{v for v,d in dist.items() if d<=j})
        assert nx.shortest_path_length(K,I[0],I[-1])==len(I)-1
        cut=set(I[:r])|set(I[-r:])|{v for v,d in dist.items() if d==j}
        assert all(v in cut for v,w in nx.edge_boundary(G,K))
        C["bands"]+=1
        C["restored sites"]+=len(K)

for _ in range(800):
    k=R.randrange(2,9)
    pairs=[tuple(R.sample(range(k),2)) for i in range(R.randint(2,11))]
    parity=[0]*(1<<len(pairs))
    cnt=Counter()
    for i in range(len(pairs)):
        a,b=pairs[i]
        for x in range(1<<i):
            parity[x+(1<<i)]=parity[x]^(1<<a)^(1<<b)
    m=0
    for x,w in enumerate(parity):
        if not w:
            m+=1
            for i in range(len(pairs)):
                cnt[i]+=x>>i&1
    G=nx.MultiGraph()
    for i,(a,b) in enumerate(pairs):
        G.add_edge(a,b,key=i)
    for i,(a,b) in enumerate(pairs):
        G.remove_edge(a,b,key=i)
        assert 2*cnt[i]==(m if nx.has_path(G,a,b) else 0)
        G.add_edge(a,b,key=i)
    C["even sets"]+=m
    C["multigraphs"]+=1
for k,n in sorted(C.items()):
    print(k,n)
