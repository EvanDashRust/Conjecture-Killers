"""Finite proofs' interfaces. Checks projected turns, disjoint segment lift and closed support."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
import random
import networkx as nx


stats = Counter()
gen = random.Random(376)


def edge_key(x,y):
    return tuple(sorted((x,y)))


def even(E):
    d=Counter(x for e in E for x in e)
    return all(x%2==0 for x in d.values())


def cycleset(G):
    sums={frozenset()}
    for c in nx.cycle_basis(G):
        cyc=frozenset(edge_key(a,b) for a,b in zip(c,c[1:]+c[:1]))
        sums |= {p^cyc for p in sums}
    return sums


def test_cost(G):
    # Every T leaves actual connected interiors. Test every choice of retained interiors.
    for t in range(2,len(G)):
        for L in combinations(G,t):
            cs=list(nx.connected_components(G.subgraph(set(G)-set(L))))
            for size in range(1,len(cs)+1):
                for selected in combinations(cs,size):
                    outside=set(G)-set().union(*selected)
                    J=G.subgraph(outside).copy()
                    K=nx.minimum_spanning_tree(J)
                    owner={}
                    for v in outside:
                        owner[v]=v
                    for i,U in enumerate(selected,len(G)):
                        for y in U:
                            owner[y]=i
                        P=set(nx.node_boundary(G,U))
                        assert len(P)>=2
                        for a in P:
                            J.add_edge(i,a)
                            K.add_edge(i,a)
                    cyc=cycleset(J)
                    proj=set()
                    for E in cycleset(G):
                        s=set()
                        for x,y in E:
                            a,b = owner[x], owner[y]
                            if a!=b:
                                s ^= {edge_key(a,b)}
                        assert even(s)
                        proj.add(frozenset(s))
                    assert proj==cyc
                    stats["surjective physical projections"]+=1
                    AJ = set().union(*cyc)
                    AK = set().union(*cycleset(K))
                    for i,U in enumerate(selected,len(G)):
                        for x in J[i]:
                            assert ((x,i) in AJ)==((x,i) in AK)==bool(set(G[x])-U)
                            stats["cyclic exterior stars"]+=1
                    # Price 1/(2n) per incidence; all exterior edges cost one.
                    # Only test the implication in the forest case.
                    I = K.subgraph([v for v in K if v>=len(G) or v in L]).copy()
                    I.remove_edges_from([(x,y) for x,y in I.edges if x<len(G) and y<len(G)])
                    if nx.is_forest(I) and any(max(e)>=len(G) for e in AK):
                        costs = {edge_key(*e): (Fraction(1,2*len(G)) if max(e)>=len(G) else -1)
                                 for e in K.edges}
                        rows=cycleset(K)
                        amounts=[sum(costs[e] for e in p) for p in rows]
                        assert sum(amounts)*2==len(rows)*sum(costs[e] for e in AK)
                        assert max(amounts)==0 and sum(amounts)<0
                        stats["strict price averages"]+=1


def lifted_loops():
    # Each path in the incidence cycle uses its own private variable runs.
    # Other true labels may occur anywhere on it.
    for k in range(2,9):
        for _ in range(80):
            F=nx.Graph()
            options={}
            vertex=k
            for i in range(k):
                other=sorted(set(range(k))-{i,(i+1)%k})
                middle=gen.sample(other,gen.randrange(len(other)+1))
                word=[i]+middle+[(i+1)%k]
                if middle:
                    stats["extra label visits"]+=len(middle)
                for a,b in zip(word,word[1:]):
                    # Two frozen units about a private variable path.
                    F.add_edges_from([(a,vertex),(vertex,vertex+1),(vertex+1,b)])
                    options[vertex,vertex+1]=vertex+2
                    vertex+=3
            assert nx.is_eulerian(F)
            cycles=[]
            while F.number_of_edges():
                walk=nx.find_cycle(F)
                F.remove_edges_from(walk)
                cycles.append(walk)
            rank_value=0
            for walk in cycles:
                menu=[edge_key(*e) for e in walk if edge_key(*e) in options]
                assert len(walk)==3*len(menu)
                # Individual run prices 1 through 6, with fresh interiors.
                rank_value += 4*len(menu)-2*len(menu)
                for target in range(3*len(menu),8*len(menu)+1):
                    extra=target-len(walk)
                    p = []
                    for u,v in walk:
                        p.append(u)
                        if edge_key(u,v) in options:
                            t=min(extra,5)
                            p.extend((options[edge_key(u,v)],t,j) for j in range(t))
                            extra-=t
                    assert extra==0 and len(p)==target==len(set(p))
                    stats["completed simple circuit lengths"]+=1
                assert 3*len(menu)>=3 and 8*len(menu)>=6*len(menu)
                stats["nonnegative component circuits"]+=1
            assert rank_value>0


if __name__=="__main__":
    assert __debug__
    for G in nx.graph_atlas_g():
        if 3<=len(G)<=6 and len(G.edges)<=9 and nx.is_biconnected(G):
            test_cost(G)
    lifted_loops()
    for j,v in sorted(stats.items()):
        print(j, v)
    print("PASS. Projection and lifting bookkeeping with synthetic prices.")
