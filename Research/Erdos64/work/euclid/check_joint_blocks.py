"""Joint tests for cut projections, connected sites and prescribed neighbor budgets."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def exercise(g,sublist,Z,rng,cnt,exhaustive):
    bs=[set(q) for q in nx.biconnected_components(g)]
    F=nx.Graph()
    for i,sites in enumerate(bs):
        F.add_edges_from((('b',i),u) for u in sites)
    assert nx.is_tree(F)
    root=min(g)
    parent={v:u for u,v in nx.bfs_edges(F,root)}
    marks={i:{parent['b',i]} | {u for u in bs[i] if rng.randrange(4)==0}
           for i in sublist}
    q=0
    extra=0
    for i in sublist:
        node=('b',i)
        Q={nx.shortest_path(F,node,u)[1] for u in Z}
        q+=len(Q)
        for j in sublist:
            if i!=j:
                overlap=bs[i]&bs[j]
                extra+=len(overlap-marks[i])
                marks[i]|=overlap
    assert extra<=2*len(sublist)
    assert q<=2*(len(sublist)+len(Z))
    R={}
    for i in sublist:
        D=g.subgraph(bs[i])
        start=min(marks[i])
        R[i]=set().union(*(set(nx.shortest_path(D,start,z)) for z in marks[i]))
    cut=set().union(*R.values())
    for i in R:
        assert R[i]==cut&bs[i]
    cnt["projections"]+=q
    cnt["lists"]+=1
    for W in nx.connected_components(g.subgraph(set(g)-cut)):
        touched=[i for i in sublist if bs[i]&W]
        assert len(touched)<=1
        if not touched:
            continue
        i,=touched
        feet={x:min(set(g[x])&R[i]) for x in W & bs[i] if set(g[x])&R[i]}
        for x,y in combinations(sorted(feet),2):
            a,b=feet[x],feet[y]
            back=nx.shortest_path(g.subgraph(R[i]),b,a)
            paths=(nx.all_simple_paths(g.subgraph(W),x,y) if exhaustive
                   else [nx.shortest_path(g.subgraph(W),x,y)])
            for p in paths:
                assert set(p)<=bs[i]
                cycle=p+back
                assert nx.is_simple_path(g,cycle) and g.has_edge(cycle[-1],x)
                assert set(cycle)<=bs[i] and len(cycle)>=len(p)+1
                cnt["target closings"]+=1
    return len(cut)


if __name__=='__main__':
    rng=Random(640521)
    cnt=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or len(g)>6 or not nx.is_connected(g):
            continue
        bs=list(nx.biconnected_components(g))
        for k in range(1,len(bs)+1):
            for I in combinations(range(len(bs)),k):
                exercise(g,I,set(rng.sample(list(g),2)),rng,cnt,True)
    for k in [2,5,20,50]:
        g=nx.windmill_graph(k,5)
        for i in range(5):
            exercise(g,list(range(k)),set(rng.sample(list(g),k)),rng,cnt,False)
        cnt['highest repeated entrance']=k
    print('All nonempty block lists on connected atlas graphs from order 3 to 6. Windmills exercise repeated entrances.')
    print(sorted(cnt.items()))
