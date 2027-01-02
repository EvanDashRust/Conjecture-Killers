"""Run python -B shared_port_forest_check.py with NetworkX."""
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(520315)


def steiner(G,feet):
    others = sorted(set(G)-feet)
    for t in range(len(others)+1):
        for extra in combinations(others,t):
            part = G.subgraph(feet|set(extra))
            if nx.is_connected(part):
                return nx.minimum_spanning_tree(part)
    raise AssertionError()


def branches(G):
    tests = 0
    d = dict(nx.all_pairs_shortest_path_length(G))
    for size in (2,3):
        for feet in combinations(G,size):
            T = steiner(G,set(feet))
            marks = set(feet)|{v for v in T if T.degree(v)!=2}
            for a,b in combinations(marks,2):
                p = nx.shortest_path(T,a,b)
                if set(p[1:-1])&marks:
                    continue
                assert d[a][b]==len(p)-1
                for j,x in enumerate(p[1:-1],start=1):
                    for y in set(T)-set(p):
                        assert d[x][y]>=min(j,len(p)-1-j)
                tests += 1
    return tests


def edge(a,b):
    return tuple(sorted([a,b]))


def extraction(m,b):
    G = nx.Graph()
    labels = list(range(b))
    tips = list(range(b,b+m))
    G.add_nodes_from(labels+tips)
    chunks = {}
    for j,x in enumerate(tips):
        G.add_edge(x,rng.choice(labels))
        if j and rng.randrange(5):
            y = tips[j-1]
            chunks[edge(x,y)]=rng.randint(20,30)
            G.add_edge(x,y)
    bridges = {edge(u,v) for u,v in nx.bridges(G)}
    assert len(set(chunks)&bridges)<=b-1
    cyc = [{edge(a,b) for a,b in zip(p,p[1:]+p[:1])}
           for p in nx.cycle_basis(G)]
    counts = {e:0 for e in chunks}
    for bits in range(2**len(cyc)):
        empty = set()
        for i,cycle in enumerate(cyc):
            if (bits>>i)&1:
                empty ^= cycle
        Z = nx.Graph()
        Z.add_edges_from(empty)
        assert all(Z.degree(v)%2==0 for v in Z)
        for e in empty:
            if e in chunks:
                counts[e]+=1
        while Z.number_of_edges():
            cycle = nx.find_cycle(Z)
            assert all(v in Z for u,v in cycle)
            assert len({u for u,v in cycle})==len(cycle)
            assert any(edge(a,b) in chunks for a,b in cycle)
            Z.remove_edges_from(cycle)
    for e in chunks:
        assert 2*counts[e]==(0 if e in bridges else 2**len(cyc))
    return 2**len(cyc),len(chunks)


if __name__=="__main__":
    Gs = [G for G in nx.graph_atlas_g() if 3<=len(G)<=6 and nx.is_connected(G)]
    print("Graphs and minimum-tree segments",len(Gs),sum(map(branches,Gs)))
    data = [extraction(rng.randint(3,9),rng.randint(1,5)) for _ in range(150)]
    print("Trees of tips, even lists, chunks",len(data),*map(sum,zip(*data)))
