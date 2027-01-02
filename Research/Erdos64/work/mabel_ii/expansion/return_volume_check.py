"""Physical return core, frontier rank, excursion and articulation controls."""
from collections import Counter
from itertools import combinations,pairwise
from random import Random
import networkx as nx

counts=Counter()
rng=Random(640042)

def edges(nodes):
    return {tuple(sorted(e)) for e in pairwise(nodes)}

def rank(cols):
    basis={}
    for col in cols:
        while col:
            i=col.bit_length()
            if i not in basis:
                basis[i]=col
                break
            col^=basis[i]
    return len(basis)

def test(G,T):
    paths={}
    for a,b in combinations(sorted(T),2):
        H=G.subgraph((set(G)-T)|{a,b})
        for p in nx.all_simple_paths(H,a,b):
            for e in edges(p):
                paths[e]=min(len(p)-1,paths.get(e,len(G)))
    F=nx.Graph()
    F.add_nodes_from(T)
    F.add_edges_from(sorted(paths))
    assert edgeset(G.subgraph(F))==set(paths)
    for c in nx.connected_components(G.subgraph(set(G)-set(F))):
        assert len(nx.node_boundary(G,c))<=1
        counts['private components']+=1
    E=sorted(paths)
    ids={e:1<<i for i,e in enumerate(E)}
    short=[]
    for cycle in nx.simple_cycles(F,length_bound=4):
        short.append(edges(cycle+cycle[:1]))
    tau=len(E)-len(F)+nx.number_connected_components(F)-rank(
        sum(ids[e] for e in s) for s in short)
    assert tau>=0
    for t in range(1,5):
        J=nx.Graph()
        J.add_nodes_from(T)
        J.add_edges_from(e for e,d in paths.items() if d<=t)
        left=edgeset(F)-edgeset(J)
        b=sum(any(tuple(sorted((x,y))) in left for y in F[x]) for x in J)
        H=nx.Graph()
        H.add_edges_from(left)
        assert all(len(c&set(J))>=2 for c in nx.connected_components(H))
        gain={e for s in short if s&edgeset(J) for e in s}&left
        assert all(paths[e]<=t+4 for e in gain)
        assert 4*len(gain)>=b-2*nx.number_connected_components(J)-2*tau
        counts['excursion edges']+=len(gain)
        counts['boundary controls']+=1
    counts['core tests']+=1

def edgeset(H):
    return {tuple(sorted(e)) for e in H.edges}

def block_excess(G):
    z=sum(G.degree(x)<3 for x in G)
    for B in nx.biconnected_components(G):
        if len(B)>2 and sum(G.degree(x)<3 or x in set(nx.articulation_points(G))
                            for x in B)<2:
            return
    excess=sum(max(0,sum(G.subgraph(B).degree(x)<3 for x in B)-2)
               for B in nx.biconnected_components(G))
    assert excess<=z
    counts['excess controls']+=1

if __name__=="__main__":
    for G in nx.graph_atlas_g():
        if len(G)<3:
            continue
        block_excess(G)
        for _ in range(2):
            T=set(rng.sample(sorted(G),rng.randint(2,len(G))))
            test(G,T)
    for k,v in sorted(counts.items()):
        print(k,v)
