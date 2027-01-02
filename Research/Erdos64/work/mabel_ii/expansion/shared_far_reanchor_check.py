"""Run python -B shared_far_reanchor_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(4823)


def parts(G,A,Q):
    H = G.subgraph(set(G)-Q)
    D = max(nx.connected_components(H),key=lambda B:(len(B&A),len(B)))
    if len(D&A)<2:
        return None
    C = set()
    for x,y in combinations(D&A,2):
        for path in nx.all_simple_paths(H,x,y):
            C.update(path)
    data = {}
    for W in nx.connected_components(G.subgraph(D-C)):
        B = set(nx.node_boundary(G,W))
        a, = B&C
        assert B-{a}<=Q
        for site in W:
            data[site] = (W,a,B&Q)
    return D,C,data


def trials():
    total = moves = doubled = distinct = 0
    for trial in range(650):
        n = rng.randint(6,11)
        G = nx.path_graph(n)
        q = 2*n
        nx.add_path(G,[0,q,n-1])
        for v in range(1,n-1):
            nx.add_path(G,[v,v+n,q])
        if trial%3:
            for x,y in combinations(range(n),2):
                if rng.randrange(30)==0:
                    G.add_edge(x,y)
        assert nx.is_biconnected(G)
        A = set(rng.sample(range(n),rng.randint(4,6)))
        Q = {q}
        sequence = []
        for step in range(3):
            record = parts(G,A,Q)
            if record is None or (sequence and not record[0]<=sequence[-1][0]):
                break
            D,C,table = record
            if sequence:
                assert C<=sequence[-1][1]
            sequence.append(record)
            if trial%3:
                subset = {x for x in C if rng.randrange(7)==0}
            else:
                subset = {min(C)}
            Q = Q|subset
        if len(sequence)!=3:
            continue
        chosen = {}
        for v in range(n+1,2*n-1):
            if all(v in r[2] for r in sequence):
                chosen[sequence[-1][2][v][1]]=v
        for D,C,table in sequence:
            assert len({table[v][1] for v in chosen.values()})==len(chosen)
        distinct += int(len(chosen)>=2)
        for v in chosen.values():
            count = 0
            for step in (0,1):
                U,a,B = sequence[step][2][v]
                W,b,T = sequence[step+1][2][v]
                assert U<=W and q in B and B<=T
                if a!=b:
                    assert a in W and len(T)>len(B)
                    count += 1
                    moves += 1
            if count==2:
                assert len(sequence[-1][2][v][2])>=3
                doubled += 1
            total += 1
    # Force a surviving hanging part to gain two new labels.
    G = nx.Graph([(0,1),(1,2),(2,3),(2,4),(4,5),(4,6),(1,7)])
    G.add_edges_from((8,v) for v in (0,3,5,6,7))
    assert nx.is_biconnected(G)
    A = {0,3,5,6}
    Q = {8}
    out = []
    for site in (0,3,5):
        D,C,F = parts(G,A,Q)
        out.append((F[7][1],len(F[7][2])))
        Q.add(site)
    assert out==[(1,1),(2,2),(4,3)]
    assert total and moves and distinct
    return total,moves,doubled,distinct,out


if __name__=="__main__":
    print("Final branches, moved, twice moved, multiple joints, fixture",trials())
