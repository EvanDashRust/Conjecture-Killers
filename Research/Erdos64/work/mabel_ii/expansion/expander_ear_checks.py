"""Local finite tests of the four-contact and window arguments.

Run python -B expander_ear_checks.py with NetworkX. The fixtures check
identities on arbitrary physical graphs. They are not order minima.
"""
from collections import Counter
from itertools import combinations,permutations
from random import Random

import networkx as nx


def trees():
    rng=Random(762037)
    stats=Counter()
    for n in range(4,10):
        for T in nx.nonisomorphic_trees(n):
            leaves=[v for v in T if T.degree(v)==1]
            if len(leaves)<4:
                continue
            for a,b in T.edges:
                T[a][b]["w"]=rng.randrange(1,1000)
            dst=dict(nx.all_pairs_dijkstra_path_length(T,weight="w"))
            P={a:dict(nx.single_source_shortest_path(T,a)) for a in leaves}
            for x in combinations(leaves,4):
                for a,b,c,d in permutations(x):
                    gaps=[rng.randrange(1,80) for _ in range(3)]
                    D0=dst[a][b]+dst[c][d]
                    D1=dst[a][c]+dst[b][d]
                    D2=dst[a][d]+dst[b][c]
                    assert sorted([D0,D1,D2])[-2:]==[max(D0,D1,D2)]*2
                    canonical=set(P[a][b]).isdisjoint(P[c][d])
                    assert canonical==(D0<max(D1,D2))
                    if not canonical:
                        base=D0+gaps[0]+gaps[2]
                        alt=max(D1,D2)+sum(gaps)+gaps[1]
                        assert alt-base==2*gaps[1]
                        stats["price tests"]+=1
                    stats["tripod ties"]+=D1==D2==D0
                    stats["orders"]+=1
            if len(leaves)<=6:
                for order in permutations(leaves):
                    aligned=all(set(P[a][b]).isdisjoint(P[c][d])
                                for a,b,c,d in combinations(order,4))
                    if aligned:
                        assert max(dict(T.degree).values())<=3
                        core=T.copy()
                        core.remove_nodes_from(leaves)
                        high=[v for v in core if T.degree(v)==3]
                        for v in high:
                            pieces=list(nx.connected_components(nx.restricted_view(T,[v],[])))
                            assert sum(sum(j in leaves for j in part)>=2 for part in pieces)<=2
                        stats["ordered trees"]+=1
    print("Four-terminal tree checks",dict(stats))


def shortcuts():
    rng=Random(199287)
    count=Counter()
    for _ in range(2000):
        n=rng.randrange(6,41)
        weights=[rng.randrange(0,21) for _ in range(n)]
        pos=[0]
        for price in weights:
            pos.append(pos[-1]+price)
        visit=[0]+rng.sample(range(1,n),rng.randrange(1,n))+[n]
        ears=[]
        intervals=set()
        for a,b in zip(visit,visit[1:]):
            i,j=sorted((a,b))
            if pos[i]==pos[j]:
                continue
            ears.append((i,j))
            intervals.update(range(pos[i],pos[j]))
        keep=[]
        cover=set()
        for i,j in sorted(ears,key=lambda e:pos[e[1]]-pos[e[0]],reverse=True):
            box=set(range(pos[i],pos[j]+1))
            if not box & cover:
                keep.append((i,j))
                cover.update(box)
        assert 3*sum(pos[j]-pos[i] for i,j in keep)>=len(intervals)
        # Test simultaneous substitutions even in a different contact order,
        # including zero light-price increments on the unchanged base path.
        cycle=nx.cycle_graph(n+2)
        for i,j in sorted(keep):
            for k in range(i,j):
                cycle.remove_edge(k,k+1)
            z=(i,j)
            cycle.add_edges_from([(i,z),(z,j)])
        cycle.remove_nodes_from(list(nx.isolates(cycle)))
        assert nx.is_connected(cycle) and all(d==2 for _,d in cycle.degree)
        count["simple lifts"]+=1
        count["disjoint substitutions"]+=len(keep)
    print("Window controls",dict(count))


def witness_cycles():
    count=0
    for n in (41,52,65,81):
        g=nx.wheel_graph(n)
        best={frozenset(e):None for e in g.edges}
        B=400
        for C in nx.simple_cycles(g):
            if B/100<=len(C)<=B:
                for e in zip(C,C[1:]+C[:1]):
                    best[frozenset(e)]=len(C)
        assert all(best.values())
        count+=len(best)
    print("Fixed edge threshold tests",count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    trees()
    shortcuts()
    witness_cycles()
