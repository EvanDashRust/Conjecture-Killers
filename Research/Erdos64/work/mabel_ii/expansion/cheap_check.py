"""Deterministic checks for the bounded-price count and arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx


rng=Random(641531)
count=Counter()


def tree_signatures():
    for _ in range(600):
        n=rng.randrange(5,37)
        G=nx.Graph()
        G.add_edges_from((rng.randrange(j),j) for j in range(1,n))
        leaves=sorted(w for w in G if G.degree(w)==1)
        rng.shuffle(leaves)
        a,b=leaves[0],leaves[-1]
        R=nx.shortest_path(G,a,b)
        buckets=defaultdict(list)
        for i,x in enumerate(leaves[1:-1],1):
            xa=nx.shortest_path(G,x,a)
            j0=next(w for w in xa if w in R)
            w=xa.index(j0)
            j=R.index(j0)
            assert w>0
            u=nx.shortest_path_length(G,a,x)-i
            v=nx.shortest_path_length(G,b,x)-(len(leaves)-1-i)
            assert u==j+w-i and v==len(R)-1-j+w-(len(leaves)-1-i)
            buckets[u,v].append((i,j,w))
        for data in buckets.values():
            assert len({(w,j-i) for i,j,w in data})==1
            used=set()
            for (i,j,w),(ip,jp,wp) in zip(data[::2],data[1::2]):
                P=nx.shortest_path(G,leaves[i],leaves[ip])
                assert not (set(P)&used)
                used.update(P)
                assert len(P)-1-(ip-i)==2*w
                count["ordered tree turns"]+=1
            count["tree signatures"]+=len(data)


def power_reversals():
    for s in range(1,33):
        for b in range(1,s+1):
            for p in (1,2,4,8,16):
                if p==s:
                    continue
                H=nx.path_graph(s+b+1)
                arm1=[0]+[("a",j) for j in range(1,p)]+[s]
                arm2=[b]+[("b",j) for j in range(1,p)]+[s+b]
                nx.add_path(H,arm1)
                nx.add_path(H,arm2)
                P=arm1+list(range(s-1,b-1,-1))+arm2[1:]
                assert nx.is_simple_path(H,P)
                assert len(P)-1-s-b==2*p-2*b
                count["powered reversals"]+=1


def hull_projection():
    # Test every proper path of a connected off-rail region, with repeated labels.
    for _ in range(480):
        m=rng.randrange(1,8)
        U=nx.Graph()
        U.add_nodes_from(range(m))
        U.add_edges_from((rng.randrange(j),j) for j in range(1,m))
        for a,b in combinations(range(m),2):
            if rng.randrange(12)==0:
                U.add_edge(a,b)
        q=rng.randrange(2,6)
        B=list(range(m,m+q))
        G=U.copy()
        for y in B:
            G.add_edge(y,rng.randrange(m))
            if rng.randrange(3)==0:
                G.add_edge(y,rng.randrange(m))
        paths={}
        for a,b in combinations(B,2):
            J=G.subgraph(set(U)|{a,b})
            paths[a,b]=list(nx.all_simple_paths(J,a,b))
        largest={e:max(len(P)-1 for P in values) for e,values in paths.items()}
        for bit in range(1,1<<(q-1)):
            A={m+i for i in range(q) if bit>>i&1}
            K=max(v for e,v in largest.items() if len(A&set(e))==1)
            assert max(largest.values())<=2*K
            count["all cut maximum tests"]+=1
        # All low witnesses within each connected ordinary part after deleting labels.
        x=B[0]
        low=max(largest[x,y] for y in B[1:])
        F0=nx.Graph()
        for y in B[1:]:
            for P in paths[x,y]:
                nx.add_path(F0,P)
        for C in nx.connected_components(F0.subgraph(U)):
            for w in C & set(F0[x]):
                assert nx.eccentricity(F0.subgraph(C),w)<=2*low
                count["entrance eccentricities"]+=1


def exact_rates():
    for a in range(101):
        q=2+F(a,300)
        for j in range(1,50):
            th=F(j,400)
            assert 1-8*th>0
            assert 1-th+4*(1-4*th)>q
            assert th*(q+4)<1
            x=(2-th)/(q+2-th)
            assert F(1,1+q)<x<F(1,2)
            assert x+(x-1)*(2-th)/q==0
            count["rational exponent checks"]+=1
    assert (2-F(1,8))/(4-F(1,8))==F(15,31)
    assert F(1,215*10**4)>F(44,10**8)
    for a in range(3,200):
        x=F(a,5*a+3)
        assert 0<x<F(1,5)


if __name__=="__main__":
    tree_signatures()
    power_reversals()
    hull_projection()
    exact_rates()
    for name,n in sorted(count.items()):
        print(name,n)
    print("PASS. Tree, price, exposure and rate controls only.")
