"""Finite controls for expander_reserve_torso.md's two source arguments."""
from itertools import combinations, combinations_with_replacement
import networkx as nx


def edge(a,b):
    return frozenset((a,b))


def test_anchor(J):
    # Test all pairs of sites, with a site on an edge represented by that edge.
    vertices = list(J)
    E = {edge(a,b) for a,b in J.edges}
    cases = adjacent = independent = missed = 0
    for u,v in combinations_with_replacement(vertices+sorted(E,key=sorted),2):
        if u==v and isinstance(u,int):
            continue
        occupations = {w for w in (u,v) if isinstance(w,frozenset)}
        one = next((f for f in E if all(w==f or w in f for w in (u,v))), None)
        T = J.copy()
        if one is not None:
            e = one
        else:
            for f in occupations:
                a,b = sorted(f)
                T.remove_edge(a,b)
                T.add_edges_from([(a,f),(b,f)])
            T.add_edge(u,v)
            e = edge(u,v)
        assert nx.node_connectivity(T)>=3
        T.remove_edge(*e)
        cases += 1
        A = E-occupations-{e}
        present = {f:set() for f in A}
        for P in nx.all_simple_paths(T,*e):
            links = {edge(a,b) for a,b in zip(P,P[1:])}
            for f in A&links:
                present[f].update(links)
        for f in A:
            candidates = {g for g in A if not g&(e|f)}
            lost = candidates-present[f]
            missed += len(lost)
            assert present[f]
            if f&e:
                adjacent+=1
                assert not lost
            else:
                independent+=1
                assert len(lost)<=1
                if lost:
                    W = T.copy()
                    W.remove_edges_from([tuple(f),tuple(next(iter(lost)))])
                    assert not nx.is_connected(W)
    return cases,adjacent,independent,missed

def test_parts(h):
    # K3,3 has three open parts with the same three exterior sites.
    G = nx.complete_bipartite_graph(3,3)
    open_sites = []
    for i in range(3,6):
        W = {i}
        for j in range(1,h+1):
            P = [0] + list(range(len(G),len(G)+j)) + [i]
            nx.add_path(G,P)
            W.update(P[1:-1])
        open_sites.append(W)
    for W in open_sites:
        assert nx.is_biconnected(G.subgraph(set(G)-W))
    checks = 0
    for x,y in combinations(G,2):
        prices = {len(P)-1 for P in nx.all_simple_paths(G,x,y)}
        assert any(all(c+j in prices for j in range(1,h+1)) for c in prices)
        checks+=1
    return checks


if __name__=="__main__":
    graphs = [T for T in nx.graph_atlas_g() if 4<=len(T)<=5 and nx.node_connectivity(T)>=3]
    graphs += [nx.wheel_graph(7),nx.circular_ladder_graph(3),nx.cubical_graph()]
    stats = [test_anchor(J) for J in graphs]
    print("graphs, pairs, adjacent, independent, cut misses",len(stats),*map(sum,zip(*stats)))
    print("all tested physical pairs on three shared parts",sum(test_parts(i) for i in range(1,4)))
