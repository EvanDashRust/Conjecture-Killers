"""Metric bags, growing an induced path to a bag, and intervening returns."""
from collections import Counter
from random import Random
import networkx as nx

C=Counter()
rng=Random(644203)


def bags(G):
    root=min(G)
    dist=nx.single_source_shortest_path_length(G,root)
    tree=nx.Graph()
    parts=[]
    part={}
    for r in range(max(dist.values())+1):
        R=G.subgraph(x for x in G if dist[x]>=r)
        for comp in nx.connected_components(R):
            group={x for x in comp if dist[x]==r}
            assert group
            i=len(parts)
            parts.append(group)
            tree.add_node(i)
            if r:
                parents={part[y] for x in group for y in G[x] if dist[y]==r-1}
                assert len(parents)==1
                tree.add_edge(i,parents.pop())
            for x in group:
                part[x]=i
    assert nx.is_tree(tree)
    values=[U.copy() for U in parts]
    for i,j in tree.edges:
        i,j=sorted((i,j))
        values[j].update(parts[i])
    return tree,values


def test_model(G):
    tree,V=bags(G)
    # The cell graph contains intersections and adjacencies.
    family=[{x} for x in G]
    for x in G:
        for y in G[x]:
            if x<y:
                family.append({x,y})
    for i in range(3):
        v=rng.choice(list(G))
        family.append({v,*G[v]})
    H=nx.Graph()
    H.add_nodes_from(range(len(family)))
    for i,A in enumerate(family):
        meets=set(A)
        for x in A:
            meets.update(G[x])
        H.add_edges_from((i,j) for j,B in enumerate(family[:i]) if meets&B)
    loc=[]
    for U in family:
        nodes=[i for i,v in enumerate(V) if U&v]
        assert nx.is_connected(tree.subgraph(nodes))
        loc.append(set(nodes))
        C['connected cell subtrees']+=1
    assert all(loc[x]&loc[y] for x,y in H.edges)
    C['modeled adjacencies']+=len(H.edges)
    C['metric decompositions']+=1


def induced(G):
    # Every strict majority in G meets one centroid bag, regardless of
    # whether it was obtained with few deletions. Run until one is lost.
    tree,V=bags(G)
    original=G.number_of_nodes()
    for i,S in enumerate(V):
        test=nx.connected_components(G.subgraph(set(G)-S))
        if all(2*len(U)<=original for U in test):
            break
    else:
        raise AssertionError
    for v in sorted(S)[:4]:
        p=[v]
        prev=set(G)
        gone=set()
        while True:
            add=gone|set(G[p[-1]])|{p[-1]}
            new=max(nx.connected_components(G.subgraph(set(G)-add)),key=len,default=set())
            if 2*len(new)<=original:
                break
            assert new<=prev and S&new
            pivot=sorted(set(G[p[-1]])&prev&(add-gone))
            pick=next(x for x in pivot if set(G[x])&new)
            gone=add
            p.append(pick)
            prev=new
            assert nx.is_simple_path(G,p) and len(G.subgraph(p).edges)==len(p)-1
            C['one induced extension']+=1
        if len(p)>1:
            src=p[-1]
            reach=G.subgraph(prev|{src})
            dest=min(prev&S)
            p+=nx.shortest_path(reach,src,dest)[1:]
            assert p[0] in S and p[-1] in S
            assert nx.is_simple_path(G,p) and len(G.subgraph(p).edges)==len(p)-1
            C['induced paths returning to the bag']+=1
            C['longest illustrative path']=max(C['longest illustrative path'],len(p)-1)


def close_windows():
    for _ in range(900):
        m=rng.randint(1200,8300)
        d=rng.randint(2,20)
        # Route through old path sites in arbitrary order; some open route
        # vertices can occupy the alternate interiors of complete windows.
        middle=rng.sample(range(1,m),d-1)
        visits=[0]+middle+[m]
        gaps=[(abs(y-x),x,y) for x,y in zip(visits,visits[1:])]
        span,x,y=max(gaps)
        assert d*span>=m
        x,y=sorted((x,y))
        W=rng.randint(1,17)
        windows=[(i,min(m,i+W)) for i in range(0,m,W)]
        intact=[(a,b) for a,b in windows if x<=a and b<=y]
        conflicts=set(rng.sample(intact,min(len(intact),d)))
        good=sum(b-a for a,b in intact if (a,b) not in conflicts)
        assert span-good<=(d+2)*W
        C['arc and activation losses']+=1


if __name__=='__main__':
    for G in nx.graph_atlas_g():
        if 2<=len(G)<=6 and nx.is_connected(G):
            test_model(G)
    for i in range(20):
        G=nx.random_regular_graph(3,92,seed=17*i+11)
        if nx.is_connected(G):
            induced(G)
    for j in range(5,12):
        induced(nx.convert_node_labels_to_integers(nx.grid_2d_graph(j,j)))
    close_windows()
    assert C['one induced extension']>300
    for name in sorted(C):
        print(name,C[name])
