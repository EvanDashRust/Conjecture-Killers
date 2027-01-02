"""Check terminal-relative even-set averaging and a repeated-bank trap."""
from collections import Counter
from itertools import combinations, product
import json
from random import Random

import networkx as nx


def basis_on_ports(edges, terminals):
    """Fundamental circuits after all terminals become vertex -1, with edge IDs."""
    def rep(v):
        return -1 if v in terminals else v
    forest=nx.Graph()
    basis=[]
    for j,(s,t) in enumerate(edges):
        x,y=rep(s),rep(t)
        forest.add_nodes_from([x,y])
        if nx.has_path(forest,x,y):
            p=nx.shortest_path(forest,x,y)
            bit=1<<j
            for a,b in zip(p,p[1:]):
                bit |= 1<<forest[a][b]["index"]
            basis.append(bit)
        else:
            forest.add_edge(x,y,index=j)
    return basis


def all_sets(basis):
    sets=[0]
    for b in basis:
        sets += [x^b for x in sets]
    return set(sets)


def parity(edges, mask):
    odd=set()
    for j,(x,y) in enumerate(edges):
        if mask>>j&1:
            odd.symmetric_difference_update([x])
            odd.symmetric_difference_update([y])
    return odd


def decompose(edges,mask,terminals):
    """Remove circuits first, then split into paths without internal terminals."""
    graph=nx.MultiGraph()
    for j,(x,y) in enumerate(edges):
        if mask>>j&1:
            graph.add_edge(x,y,key=j)
    cycles=[]
    while graph.size():
        try:
            c=nx.find_cycle(graph)
        except nx.NetworkXNoCycle:
            break
        cycles.append([j for x,y,j in c])
        graph.remove_edges_from(c)
    paths=[]
    while graph.size():
        u=next(v for v in graph if graph.degree(v)==1)
        assert u in terminals
        x=u
        row=[]
        while True:
            _,v,j=next(iter(graph.edges(x,keys=True)))
            graph.remove_edge(x,v,key=j)
            row.append(j)
            x=v
            if x in terminals:
                break
        assert u!=x
        paths.append((u,x,row))
    f=nx.Graph()
    f.add_nodes_from(terminals)
    for a,b,_ in paths:
        assert not nx.has_path(f,a,b)
        f.add_edge(a,b)
    assert {x for x in f if f.degree(x)%2}==parity(edges,mask)
    assert len(paths)<=max(0,len(terminals)-1)
    bits=[j for c in cycles for j in c]+[j for a,b,p in paths for j in p]
    assert len(bits)==len(set(bits)) and sum(1<<j for j in bits)==mask
    return cycles,paths


def weight_check(edges,terminals,counts,rng):
    basis=basis_on_ports(edges,terminals)
    candidates=all_sets(basis)
    odd={m:parity(edges,m) for m in range(1<<len(edges))}
    assert candidates=={m for m,x in odd.items() if x<=terminals}
    total=len(candidates)
    active=0
    for m in candidates:
        active |= m
    for j in range(len(edges)):
        a=sum(m>>j&1 for m in candidates)
        assert 2*a==total*((active>>j)&1)
    t=sorted(terminals)
    weights={p:rng.randrange(0,10) for p in combinations(t,2)}
    # The maximum-weight forest is computed without restricting to projected pairs.
    g=nx.Graph()
    g.add_weighted_edges_from((x,y,w) for (x,y),w in weights.items())
    cap=nx.maximum_spanning_tree(g).size(weight="weight")
    for m in candidates:
        circuits, paths=decompose(edges,m,terminals)
        cost=sum(weights[tuple(sorted([a,b]))] for a,b,_ in paths)
        assert cost<=cap
        counts["selections"]+=1
        counts["circuits"]+=len(circuits)
        counts["proper_paths"]+=len(paths)
        counts["forest_tight"]+=bool(paths) and cost==cap
        counts["hidden_repeats"]+=sum(sum(v in (a,b) for a,b,_ in paths)>1 for v in t)
    counts["systems"]+=1
    counts["marginals"]+=len(edges)


def fixture():
    # A positive-excess interval [5,11] on each of 0--1 and 1--2,
    # using serial choices 1/2, 2/4 and 2/5. Outer paths cost 4 and 12.
    inside=nx.Graph()
    outside=nx.Graph()
    nxt=3
    for lo,hi in ((0,1),(1,2)):
        chain=[lo,nxt,nxt+1,hi]
        nxt+=2
        for (x,y),variants in zip(zip(chain,chain[1:]),((1,2),(2,4),(2,5))):
            for a in variants:
                nx.add_path(inside,[x,*range(nxt,nxt+a-1),y])
                nxt+=a-1
        d=4 if lo==0 else 12
        nx.add_path(outside,[lo,*range(nxt,nxt+d-1),hi])
        nxt+=d-1
    full=nx.compose(inside,outside)
    lengths=lambda G,x,y: {len(p)-1 for p in nx.all_simple_paths(G,x,y)}
    for a,b in ((0,1),(1,2)):
        assert lengths(inside,a,b)==set(range(5,12))
    assert lengths(outside,0,2)=={16}
    assert all(1 in p[1:-1] for g in (inside,outside) for p in nx.all_simple_paths(g,0,2))
    assert 16 in lengths(inside,0,2)
    actual=sorted(set(map(len,nx.simple_cycles(full))))
    assert not any(x>=4 and x&(x-1)==0 for x in actual)
    print("repeated interior and exterior label",len(full),"vertices, lengths",actual,
          "false closure",32)


def tours():
    rng=Random(822883)
    counts=Counter()
    for _ in range(720):
        b=rng.randrange(2,8)
        old=set(range(b))
        K=nx.Graph()
        K.add_nodes_from(old)
        for _ in range(rng.randrange(1,9)):
            v=rng.choice(sorted(K))
            K.add_edge(v,len(K),cost=1)
        # Build actual private hub interiors with repeated boundary labels.
        G=K.copy()
        net=K.copy()
        active=set()
        all_cost=[]
        for j in range(rng.randrange(1,6)):
            Y=rng.sample(sorted(K),rng.randrange(2,min(len(K),6)+1))
            active.update(Y)
            v=len(G)
            G.add_node(v)
            T=nx.Graph()
            arm={}
            for y in Y:
                d=rng.randrange(1,6)
                arm[y]=d
                start=len(G)
                nx.add_path(G,[y,*range(start,start+d-1),v])
            T.add_weighted_edges_from((x,y,arm[x]+arm[y]) for x,y in combinations(Y,2))
            tree=nx.minimum_spanning_tree(T)
            counts["hub_repeated"]+=int(tree.size()>1)
            all_cost.append((Y[0],tree.size(weight="weight")))
            for u,w,z in tree.edges(data="weight"):
                net.add_edge(u,w,cost=min(z,net.get_edge_data(u,w,{}).get("cost",z)))
        for c in nx.connected_components(net):
            if not active.intersection(c):
                continue
            a=old.intersection(c)
            assert a
            base=K.subgraph(c).number_of_edges()
            mass=sum(m for y,m in all_cost if y in c)
            if len(a)==1:
                assert base
                counts["one"]+=1
                continue
            counts["several"]+=1
            tree=nx.minimum_spanning_tree(net.subgraph(c),weight="cost")
            doubled=nx.MultiGraph()
            for u,v in tree.edges():
                doubled.add_edges_from([(u,v),(u,v)])
            seq=list(nx.eulerian_circuit(doubled,source=min(a)))
            dist=dict(nx.all_pairs_shortest_path_length(G))
            d=min(dist[x][y] for x,y in combinations(a,2))
            assert len(a)*d<=2*(mass+base)
            running=0
            prev=seq[0][0]
            num=0
            for u,v in seq:
                running+=tree[u][v]["cost"]
                if v in a:
                    if v!=prev:
                        assert running>=dist[prev][v]>=d
                        num+=1
                    prev=v
                    running=0
            assert num>=len(a)
            counts["transitions"]+=num
    assert counts["one"] and counts["several"]
    print("full boundary tours", json.dumps(counts,sort_keys=True))


if __name__=="__main__":
    counts=Counter()
    rng=Random(644877)
    for g in nx.graph_atlas_g():
        if not 2<=len(g)<=5 or not nx.is_connected(g):
            continue
        for flags in range(1,1<<len(g)):
            t={v for v in g if flags>>v&1}
            weight_check(list(g.edges()),t,counts,rng)
    for _ in range(75):
        n=rng.randrange(3,7)
        edges=[(i,i+1) for i in range(n-1)]
        edges.extend((rng.randrange(n),rng.randrange(n)) for _ in range(4))
        weight_check(edges,set(rng.sample(range(n),rng.randrange(1,n+1))),counts,rng)
    print("relative cycle spaces",json.dumps(counts,sort_keys=True))
    fixture()
    tours()
