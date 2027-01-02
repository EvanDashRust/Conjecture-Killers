"""Finite tests for the additional ball and attachment deductions."""
from collections import Counter
from itertools import pairwise
from random import Random
import networkx as nx

rng=Random(640044)
counts=Counter()


def balls():
    # A family of private routes to a shared excluded set. The payment
    # sites are tested on both the common and individual deletions.
    for _ in range(35):
        D=96
        G=nx.Graph()
        j=rng.randint(5,20)
        T={('rail',i) for i in range(j)}
        Y={('high',i) for i in range(4)}
        nx.add_path(G,sorted(T))
        Z=[]
        for i in range(j):
            v,a,c=[(tag,i) for tag in ('joint','network','source')]
            y=rng.choice(sorted(Y))
            nx.add_path(G,[('rail',i),v,a,c,y])
            Z.append({v,a})
            seq=[c]+[(i,t) for t in range(1,120)]+[('rail',(i+1)%j)]
            nx.add_path(G,seq)
            for t in range(4,115,6):
                G.add_edge(seq[t],rng.choice(sorted(Y)))
        G.add_node(('tail',0))
        used=set()
        contacts=set()
        for i in range(j):
            H=G.subgraph(set(G)-Y-Z[i])
            u=('source',i)
            d=nx.single_source_shortest_path_length(H,u)
            assert min(d[t] for t in T)>D
            A={x for x in d if d[x]<=D//4}
            assert A.isdisjoint(used)
            used|=A
            for t in (10,16):
                x=(i,t)
                ys=set(G[x])&Y
                assert len(ys)==1
                v=ys.pop()
                assert (x,v) not in contacts and x in A
                contacts.add((x,v))
        assert len(contacts)<=sum(G.degree(y) for y in Y)
        counts['separate balls']+=j
        counts['distinct paid edges']+=len(contacts)


def hangs():
    for j in range(1,40):
        H=nx.path_graph(3*j+1)
        S=set(H)
        Y=set(range(-6,0))
        for i in range(j):
            w=3*i+1
            a,b,c=[(i,t) for t in range(3)]
            nx.add_path(H,[w,a,b,c,rng.choice(sorted(Y))])
            if rng.randrange(2):
                H.add_edge(a,rng.choice(sorted(Y)))
        joints=set()
        for D in nx.connected_components(H.subgraph(set(H)-S-Y)):
            b=nx.node_boundary(H,D)
            assert len(b-Y)==1 and 1<=len(b&Y)<=2
            assert joints.isdisjoint(b-Y)
            joints.update(b-Y)
            counts['single joints']+=1


if __name__=='__main__':
    balls()
    hangs()
    for k,v in sorted(counts.items()):
        print(k,v)
