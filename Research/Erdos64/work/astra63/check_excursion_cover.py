"""Small structural tests for excursion_cover. Requires networkx."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(179677)
cnt = Counter()


def cover(I):
    if not I:
        return []
    pts = sorted(set(x for a,b in I for x in range(2*a,2*b+1)))
    masks = [sum(1<<j for j,p in enumerate(pts) if 2*a<=p<=2*b) for a,b in I]
    for k in range(1,len(I)+1):
        for c in combinations(range(len(I)),k):
            z=0
            for j in c:
                z|=masks[j]
            if z+1==1<<len(pts):
                B=[I[j] for j in c]
                assert max(sum(2*a<=u<=2*b for a,b in B) for u in pts)<=2
                assert max(sum(max(a,x)<=min(b,y) for a,b in B) for x,y in I)<=3
                return c
    raise AssertionError()


for _ in range(5000):
    L = [tuple(sorted([rng.randrange(50),rng.randrange(50)]))
         for i in range(1+rng.randrange(11))]
    cnt["intervals"]+=len(L)
    cnt["selected"]+=len(cover(L))

for _ in range(1500):
    G = nx.convert_node_labels_to_integers(nx.random_labeled_tree(rng.randint(12,50),seed=rng.randrange(1<<31)))
    for i in range(4):
        G.add_edge(*rng.sample(list(G),2))
    E = rng.sample(sorted(G.edges()),rng.randrange(3))
    Y = set(rng.sample(list(G),rng.randint(1,5)))
    B = G.copy()
    B.remove_edges_from(E)
    V = B.copy()
    V.remove_nodes_from(Y)
    F = V.subgraph(max(nx.connected_components(V),key=len))
    if len(F)<2:
        continue
    s,t=rng.sample(sorted(F),2)
    Q=nx.shortest_path(G,s,t)
    f=dict(nx.single_source_shortest_path_length(F,s))
    W = []
    i=0
    for j,v in enumerate(Q[1:],1):
        if v in F:
            if j!=i+1 or not F.has_edge(Q[i],v):
                W.append(Q[i:j+1])
            i=j
    cnt['ordinary_excursions']+=len(W)
    assert len(W)<=len(Y)+len(E)
    NB = {v:sorted((u for u in B[v] if u in F),key=lambda u:(f[u],u)) for v in Y}
    for v,L in NB.items():
        if len(L)>1:
            W.append([L[0],v,L[-1]])
            cnt["extra_passages"]+=1
    I=[]
    pays=[]
    for P in W:
        x,y=P[0],P[-1]
        h=nx.shortest_path_length(F,x,y)
        c=f[x]
        a,b=c-2*h-3,c+2*h+3
        I.append((a,b))
        pay={u for u in Y if any(a<=f[j]<=b for j in NB[u])}
        pays.append(pay)
        hist=Counter(f.values())
        l=min(range(c-2*h-2,c-h),key=lambda x:hist[x])
        r=min(range(c+h+1,c+2*h+3),key=lambda x:hist[x])
        inside=F.subgraph({v for v in F if l<=f[v]<=r})
        part=nx.node_connected_component(inside,x)
        assert nx.shortest_path_length(inside,x,y)==h
        for v in part:
            if l<f[v]<r:
                assert set(B[v])<=part|pay
        Q2=nx.shortest_path(inside,y,x)
        cycle=P+Q2[1:-1]
        assert len(cycle)==len(set(cycle)) and len(cycle)>=3
        assert nx.is_simple_path(G,cycle) and G.has_edge(cycle[-1],cycle[0])
        cnt["closures"]+=1
    pick=cover(I)
    assert sum(len(pays[j]) for j in pick)<=3*len(Y)
    assert f[t] <= len(Q)-1+sum(I[j][1]-I[j][0] for j in pick)
    cnt["graphs"]+=1
for k in sorted(cnt):
    print(k,cnt[k])
