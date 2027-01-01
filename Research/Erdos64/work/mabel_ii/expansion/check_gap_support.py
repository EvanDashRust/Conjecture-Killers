"""Finite tests of the theta and red-contact steps, on actual simple paths."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx
from radial_cycle_check import key,edges

stats=Counter()
RNG=Random(739172)


def theta(G,e,f):
    a,b=e
    c,d=f
    X=G.copy()
    X.remove_edges_from([e,f])
    x,y=1000,1001
    X.add_edges_from([(a,x),(x,b),(c,y),(y,d),(x,y)])
    assert nx.node_connectivity(X)>=3
    pts=set(G)
    C=X.copy()
    C.remove_edge(a,x)
    links=list(nx.node_disjoint_paths(C,x,a))
    assert len(links)==2
    # Assign actual positive prices, even on formal subdivided edges.
    wt={key(*e):RNG.randint(1,80) for e in X.edges}
    paths=links+[[x,a]]
    cycles=[]
    for P,Q in combinations(paths,2):
        seq=P+Q[-2:0:-1]
        assert len(set(seq))==len(seq)
        cyc=edges(seq)
        cycles.append(sum(wt[t] for t in cyc))
        # There are three disjoint ways to reach different old anchors,
        # omitting the new connecting ear in the exit test.
        Y=X.copy()
        Y.remove_edge(x,y)
        for n in range(3):
            for S in combinations(X,n):
                Y1=Y.subgraph(set(X)-set(S))
                old=pts-set(S)
                survive=set(seq)-set(S)
                assert any(set(B)&old and set(B)&survive
                           for B in nx.connected_components(Y1))
                stats['exit tests']+=1
        stats['cycle anchors '+str(min(3,len(pts&set(seq))))]+=1
    assert sum(cycles)-2*cycles[0]==2*wt[key(x,a)]
    stats['adjacent' if set(e)&set(f) else 'separate']+=1


def components(G,wt):
    B=200
    UF=nx.utils.UnionFind(wt)
    H=G.edge_subgraph([e for e in wt if wt[e]<B])
    for P in nx.simple_cycles(H):
        ee=edges(P)
        assert sum(wt[e] for e in ee)<16
        UF.union(*ee)
    classes=list(UF.to_sets())
    parts=[{x for e in C for x in e} for C in classes]
    multi={v for v in G if sum(v in T for T in parts)>1}
    if len(classes)==1:return
    I=nx.Graph()
    for i,S in enumerate(parts):
        I.add_edges_from((v,-i-1) for v in multi&S)
    assert nx.is_connected(I) and min(dict(I.degree).values())>=2
    rank=len(I.edges)-len(I)+1
    assert rank>=1 and len(I.edges)<=32*rank
    J=I.copy()
    heavy={e for e,p in wt.items() if p>B}
    J.remove_nodes_from([-i-1 for i,C in enumerate(classes) if C&heavy])
    assert nx.is_forest(J)
    assert {v for e in heavy for v in e}<=multi
    stats['class forests']+=1
    stats['heavy links']+=len(heavy)


def projection(G):
    # Make a real subdivision of a new skeleton in an old one by
    # subdividing each edge independently, then adding one free old hub
    # touching all the new subdividers. Its deletion exposes the projection.
    X=nx.Graph()
    paths={}
    h=100
    for i,(u,v) in enumerate(G.edges):
        r=2*i+10
        paths[u,v]=[u,r,r+1,v]
        nx.add_path(X,paths[u,v])
        X.add_edges_from([(h,r),(h,r+1)])
    assert nx.node_connectivity(X)>=3
    heavy={key(*e) for e in X.edges if h not in e and RNG.random()<.3}
    H=X.copy()
    H.remove_node(h)
    H.remove_edges_from(heavy)
    loc={x:i for i,B in enumerate(nx.connected_components(H)) for x in B}
    marked={v for e in heavy for v in e}
    targets={}
    blue=nx.Graph()
    blue.add_nodes_from(G)
    red=set()
    for (u,v),P in paths.items():
        ee=edges(P)[:-1]
        if not set(ee)&heavy:
            blue.add_edge(u,v)
            continue
        red.add(key(u,v))
        for W in (P,P[::-1]):
            a=next(x for x,y in zip(W,W[1:]) if key(x,y) in heavy)
            assert loc[W[0]]==loc[a] and a in marked
            targets[W[0]]=a
    assert len(targets)==len(set(targets.values()))
    order={}
    for i,B in enumerate(nx.connected_components(blue)):
        tag={loc[x] for x in B}
        assert len(tag)==1
        idx=next(iter(tag))
        assert len(B & targets.keys())<=sum(loc[x]==idx for x in marked)
        order.update({x:i for x in B})
    J=nx.Graph()
    for x,y in red:
        p,q=order[x],order[y]
        if p!=q:J.add_edge(p,q)
    for path in nx.all_simple_paths(J,0,set(J)-{0}) if 0 in J and len(J)>1 else []:
        if len(path)<2:continue
        lifts=[]
        for i,j in zip(path,path[1:]):
            a,b=next((x,y) for x,y in list(red)+[(y,x) for x,y in red]
                     if order[x]==i and order[y]==j)
            if lifts:lifts.extend(nx.shortest_path(blue,lifts[-1],a)[1:])
            else:lifts.append(a)
            lifts.append(b)
        assert nx.is_simple_path(G,lifts)
        assert sum(key(x,y) in red for x,y in zip(lifts,lifts[1:]))==len(path)-1
        stats['coarse paths']+=1
    stats['subdivisions']+=1


def main():
    for G in nx.graph_atlas_g():
        if not 4<=len(G)<=7 or nx.node_connectivity(G)<3:continue
        stats['graphs']+=1
        for _ in range(3):
            e,f=RNG.sample(sorted(G.edges),2)
            if RNG.randrange(2):e=e[::-1]
            theta(G,e,f)
            wt={key(a,b):RNG.choice([1,1,2,1000]) for a,b in G.edges}
            components(G,wt)
        projection(G)
    print("Gap support",dict(sorted(stats.items())))


if __name__=="__main__":main()
