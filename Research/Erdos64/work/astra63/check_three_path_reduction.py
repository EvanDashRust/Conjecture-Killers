"""Synthetic skeleton paths. Uses networkx; no price or order preconditions."""
from random import Random
from collections import Counter
import networkx as nx
rng = Random(91549)
cnt=Counter()


def test(types):
    sides=[]
    cuts=[]
    pole=None
    gen=iter(range(10000))
    for i,t in enumerate(types):
        if t=='P':
            assert pole is not None and i+1<len(types)
            edges=[pole]
            new=pole
        else:
            H=nx.wheel_graph(rng.randint(4, 7)) if t=='R' else nx.cycle_graph(rng.randint(3, 7))
            if pole is not None:
                H.remove_edge(0,1)
                lab=dict(enumerate(pole))
            else:
                lab={}
            lab.update({v:next(gen) for v in H if v not in lab})
            edges=[(lab[u],lab[v]) for u,v in H.edges()]
            new=edges.pop(rng.randrange(len(edges))) if i+1<len(types) else None
        sites=set(sum(edges,()))|set(pole or ())|set(new or ())
        J=nx.Graph()
        J.add_nodes_from(sites)
        for u,v in edges:
            if t=='S' or rng.random()<.12:
                a,b=next(gen),next(gen)
                J.add_edges_from([(u,a),(u,b),(v,a),(v,b),(a,b)])
            else:
                J.add_edge(u,v)
        if new is not None:
            cuts.append(set(new))
        if i==0:
            s=min(sites-set(new or ()))
        if i==len(types)-1:
            target=max(sites-set(pole or ()))
        sides.append(J)
        pole=new
    G=nx.compose_all(sides)
    assert nx.is_biconnected(G) and min(dict(G.degree()).values())>=3
    U=set(G)
    for C in cuts:
        V=nx.node_connected_component(G.subgraph(set(G)-C),target)
        assert s not in V and V<=U
        assert {x for v in V for x in G[v] if x not in V}==C
        cnt["repeated" if V==U else "strict"]+=1
        U=V
    ports=[s]+[rng.choice(sorted(z)) for z in cuts]+[target]
    vol=cost=0
    for i,t in enumerate(types):
        a=max(0,i-1)
        b=min(len(types)-1,i+1)
        if a>0 and types[a]=='S':a-=1
        if b+1<len(types) and types[b]=='S':b+=1
        F=nx.compose_all(sides[a:b+1])
        vol+=len(F)
        assert nx.is_connected(F)
        assert sum(d<3 for _,d in F.degree())<=5
        x,y=ports[i:i+2]
        if x==y:
            cnt['same']+=1
            continue
        P=list(nx.node_disjoint_paths(F,x,y))
        assert len(P)>=(2 if t=='S' else 3)
        assert sum(len(B)-2 for B in P)==len(set().union(*(set(B[1:-1]) for B in P)))
        cost+=nx.shortest_path_length(F,x,y)
        cnt[t]+=1
    assert vol<=5*len(G)+2*len(sides)
    assert nx.shortest_path_length(G,s,target)<=cost
    cnt["chains"]+=1


for _ in range(350):
    seq=[rng.choice("RS")]
    for i in range(rng.randrange(1,20)):
        seq.append(rng.choice([v for v in "RPS" if v!=seq[-1] or v=="R"]))
    seq.append("R")
    test(seq)
for k in sorted(cnt):
    print(k,cnt[k])
