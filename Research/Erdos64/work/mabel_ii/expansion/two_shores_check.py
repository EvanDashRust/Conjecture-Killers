"""Block chains and persistence of two visits on actual mixed circuits."""
from collections import Counter
from itertools import combinations, product
import networkx as nx


S=Counter()


def side(G,A):
    T=set(nx.node_boundary(G,A))
    if len(A|T)==len(G):
        return
    H=nx.Graph(e for e in G.edges if A.intersection(e))
    roots=T|{u for u in A if G.degree[u]<3}
    roots=roots&set(H)
    terminals=set(nx.articulation_points(H))|roots
    blocks=list(nx.biconnected_components(H))
    R=nx.Graph()
    for k,U in enumerate(blocks, -len(blocks)):
        for x in U&terminals:
            R.add_edge(k,x)
        assert R.degree(k)>=2
    assert nx.is_forest(R)
    assert all(v in roots for v in R if R.degree(v)==1)
    assert sum(R.degree(v) for v in R if R.degree(v)>=3)<=3*len(roots)
    Q={v for v in R if R.degree(v)==2 and v not in roots}
    for X in nx.connected_components(R.subgraph(Q)):
        J = {t for t in X if t<0}
        if not J:
            continue
        P = set().union(*(blocks[i] for i in J))
        W = {x for x in P&terminals if len(set(R[x])&J)==1}
        assert len(W)==2
        V=P-W
        if V:
            if len(J)>1:
                assert nx.is_connected(G.subgraph(V))
            elif not nx.is_connected(G.subgraph(V)):
                S['split interior of one block']+=1
            assert V<=A and set(nx.node_boundary(G,V))==W,(G.edges,A,T,blocks,X,V,W,set(nx.node_boundary(G,V)))
            assert all(G.degree[u]>=3 for u in V)
            S["full open strings"]+=1
            if len(J)>1:
                S["multiblock strings"]+=1
    S["block decompositions"]+=1


def units(G, a, b, first, k):
    x=a
    stages=[]
    for j in range(k):
        u=first+3*j
        G.add_edges_from([(x,u), (u,u+1),(u+1,u+2),(u+2,u)])
        stages.append([u,u+1,u+2])
        x=u+1
    G.add_edge(x,b)
    return stages


def fixture(k, shared):
    # Fixed side edges, two synthetic switching sections, and one alternate
    # continuation representing each carrier move.
    G=nx.Graph()
    red = units(G,0,1,20,k)
    opp = (1 if shared else 2)
    blue = units(G,opp,3,100,k)
    G.add_edge(3,0)
    if not shared:
        G.add_edge(1,2)
    G.add_edges_from([(0,6),(6,1),(opp,7),(7,3)])
    assert nx.is_biconnected(G)
    e = (opp,7)
    C=[0,6,1]+([] if shared else [2])+[7,3]
    def turn(src, dst, part, vals):
        p=[src]
        for (u,v,w),b in zip(part,vals):
            p.extend([u,w,v] if b else [u,v])
        return p+[dst]
    def check(cyc):
        assert len(cyc)==len(set(cyc)) and len(cyc)>2
        assert all(G.has_edge(u,v) for u,v in zip(cyc,cyc[1:]+cyc[:1]))
    check(C)
    outcomes=set()
    for r in product(range(2),repeat=k):
        redpath = turn(0,1,red,r)
        before = redpath+([] if shared else [2])+[7,3]
        check(before)
        assert (e[0],e[1]) in zip(before,before[1:])
        f=(0,20)
        assert f in zip(before,before[1:])
        for b in product(range(2),repeat=k):
            bluepath=turn(opp,3,blue,b)
            after=redpath+bluepath[int(shared):]
            check(after)
            assert f in zip(after,after[1:])
            outcomes.add(len(after))
            S["simultaneous two-side choices"]+=1
    assert max(outcomes)-min(outcomes)==2*k and len(outcomes)==2*k+1
    S["intervals on one cycle"]+=1


def strings(h):
    G=nx.Graph()
    for j in range(h):
        old=4*j
        for a,b in combinations(range(old,old+4),2):
            if a!=old or b!=old+3:
                G.add_edge(a,b)
        G.add_edge(old+3,4*((j+1)%h))
    assert nx.is_biconnected(G)
    for j in range(1,h-1):
        side(G,set(range(4*j)))


if __name__=="__main__":
    assert __debug__
    for G in nx.graph_atlas_g():
        if 3<=len(G)<=7 and nx.is_biconnected(G):
            for v in range(1,len(G)-1):
                for x in combinations(G,v):
                    side(G,set(x))
    for k in range(1,8):
        fixture(k,True)
        fixture(k,False)
    for h in (4,7,20):
        strings(h)
    for k,v in sorted(S.items()):
        print(k,v)
    print("PASS. Mixed choices are topology tests only. The fixtures may have dyadics.")
