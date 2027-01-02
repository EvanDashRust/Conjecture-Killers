"""Finite nearest-center incidence and split accounting for path_colors."""
from random import Random
from collections import Counter
from itertools import combinations,product
import networkx as nx

stats=Counter()
rng=Random(641127)


def regions():
    for n in range(6,39,2):
        for _ in range(80):
            G=nx.random_labeled_tree(n,seed=rng)
            for j in range(rng.randrange(n//4+1)):
                x,y=rng.sample(list(G),2)
                G.add_edge(x,y)
            d=dict(nx.all_pairs_shortest_path_length(G))
            sites=rng.sample(list(G),rng.randrange(2,n+1))
            R=rng.randrange(1,5)
            centers=[]
            for v in sites:
                if all(d[w][v]>R for w in centers):
                    centers.append(v)
            cell={v:min(centers,key=lambda w:d[w][v]) for v in G}
            for w in centers:
                H=G.subgraph({v for v in G if cell[v]==w})
                assert nx.is_connected(H)
                assert all(nx.shortest_path_length(H,w,v)==d[w][v] for v in H)
                stats["connected cells"]+=1
            for v in sites:assert d[v][cell[v]]<=R
            labels={i:rng.randrange(max(2,n//6)) for i in sites}
            if any(labels[x]==labels[y] and cell[x]==cell[y] for x,y in combinations(sites,2)):
                stats["single cell repetitions"]+=1
                continue
            F=nx.Graph()
            for v in sites:F.add_edge((0,cell[v]),(1,labels[v]),site=v)
            if nx.is_forest(F):
                assert len(sites)-len(centers)<len(set(labels.values()))
                stats["forest charges"]+=1
                continue
            C=nx.cycle_basis(F)[0]
            used=set()
            total=0
            for i,u in enumerate(C):
                if u[0]:continue
                x=F.edges[C[i-1],u]['site']
                y=F.edges[u,C[(i+1)%len(C)]]['site']
                assert x!=y
                H=G.subgraph({v for v in G if cell[v]==u[1]})
                P=nx.shortest_path(H,x,y)
                assert len(P)-1<=2*R and not used.intersection(P)
                used.update(P)
                total+=len(P)-1
            assert total<len(C)*2*R
            stats["simultaneous simple turns"]+=1


def splitting():
    for h in range(1,80):
        for b in [1200*h+1,1401*h,2222*h]:
            assert (b-96*h-1)*10>=8*b
            for T,k in product(range(2*h+1),range(3)):
                assert 12*(2*h-T)+(k+6*T)<=2*(12*h+k)-k-6*T
                stats["split weights"]+=1
    for D in range(200,5500,10):
        for lam in range(1,9):
            if lam*D//4>=2:
                b=lam*D//4+1
                assert 4*b>lam*D
                assert 100*b>10*lam*D
                stats["minimum order margins"]+=1


if __name__=="__main__":
    regions()
    splitting()
    for k in sorted(stats):print(k,stats[k])
