"""Small finite consistency tests for effective_band_test.md.
No attempt to obtain a terminating LP level."""
import networkx as nx
from collections import Counter
from itertools import combinations
from random import Random


def path_sets(G, k):
    """All undirected paths of exact length k."""
    def go(path):
        if len(path)==k+1:
            if path[0]<path[-1]:
                yield tuple(path)
            return
        for v in G[path[-1]]:
            if v not in path:yield from go(path+[v])
    for v in G:yield from go([v])


def ball(G,v,r):
    return set(nx.single_source_shortest_path_length(G,v,cutoff=r))


def test(H,S,counts,rng):
    V=set(H)
    tags=dict(H.degree())
    def cut(j):
        return H.subgraph(v for v in V-S if tags[v]<=j).copy()
    charts=[cut(i) for i in range(max(tags.values())+1)]
    for j,F in enumerate(charts):
        Y=V-set(F)
        M={v for v in F if tags[v]>F.degree(v)}
        assert sum(tags[v]-F.degree(v)>=2 for v in F)<=2*len(Y)
        for i,I in enumerate(charts[:j+1]):
            if len(I)==0: continue
            for v in I:
                for r in (0,1,2):
                    layer=F.subgraph(ball(F,v,r)&set(I))
                    assert ball(layer,v,r)==ball(I,v,r)
                    counts['chart']+=1
            for p in (4,8):
                ends=set()
                witnesses=[]
                for path in path_sets(I,p-2):
                    if {path[0],path[-1]}<=M:
                        ends.update([path[0],path[-1]])
                        a=set(H[path[0]])&Y
                        b=set(H[path[-1]])&Y
                        assert not a&b
                        witnesses.append((path,min(a),min(b)))
                assert len(ends)<=2*p*(i+1)**p*len(Y)
                rng.shuffle(witnesses)
                used=set()
                projection=set()
                for path,u,v in witnesses:
                    if used&set(path):continue
                    used.update(path)
                    uv=tuple(sorted((u,v)))
                    assert uv not in projection
                    projection.add(uv)
                assert len(projection)<=2*len(Y)
                D=nx.Graph()
                D.add_edges_from(projection)
                assert not any(has_square(D,v) for v in D)
                assert all(used&set(pth) for pth,_,_ in witnesses)
                assert ends <= set().union(*(ball(I,v,p-2) for v in used))
                counts['paths']+=len(witnesses)
                counts['nonzero']+=bool(witnesses)
        # Check the distribution of doubly rooted tagged distance-one balls
        # from uniform rooting. Distinct vertex labels are retained in the test.
        out=Counter()
        rev=Counter()
        for u in F:
            for v in ball(F,u,1):
                data=tuple(sorted((w,tags[w]) for w in ball(F,u,1)|ball(F,v,1)))
                out[u,v,data]+=1
                rev[v,u,data]+=1
                counts['pairs']+=1
        assert out==rev


def has_square(G,v):
    return any(len(set(G[a])&set(G[b]))>=2 for a,b in combinations(G[v],2))


def incidence_tests():
    # Graphs which are forests of nonbridge blocks have the advertised rank
    # and degree inequalities for the full incidence structure at every L>n.
    rng=Random(36785)
    counts=Counter()
    for H in nx.graph_atlas_g():
        if len(H)<3 or any(has_square(H,v) for v in H):continue
        counts['base']+=1
        for S in (set(),set(rng.sample(sorted(H),1)),set(rng.sample(sorted(H),2))):
            test(H,S,counts,rng)
            X=H.subgraph(set(H)-S)
            centers=[set(c) for c in nx.biconnected_components(X)]
            I=nx.Graph()
            I.add_nodes_from(range(len(centers)))
            for v in X:
                inc=[j for j,c in enumerate(centers) if v in c]
                if len(inc)>=2:
                    I.add_edges_from((("port",v),j) for j in inc)
            if I:
                assert nx.is_forest(I)
                delta=sum(max(0,2-d) for _,d in I.degree())
                extra=sum(max(0,d-2) for _,d in I.degree())
                assert delta==extra+2*nx.number_connected_components(I)
                counts['trees']+=1
    for k in ('base','chart','paths','nonzero','pairs','trees'):
        print(k,counts[k])
    print("No limiting-law assertion or terminating LP level evaluated")


if __name__=="__main__":incidence_tests()
