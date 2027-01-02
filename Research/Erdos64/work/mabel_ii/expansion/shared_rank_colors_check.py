"""Run python -B shared_rank_colors_check.py with NetworkX.

Synthetic fixtures test graph identities; dyadic exclusion is not assumed.
"""
from itertools import combinations,product
from random import Random
import networkx as nx

rng = Random(62504)


def colors():
    count = 0
    for base in (nx.complete_graph(4),nx.cubical_graph(),nx.circular_ladder_graph(5)):
        u,y = next(iter(base.edges))
        T = base.copy()
        T.remove_edge(u,y)
        assert len(T[y])==2
        positions = sorted(T[y])
        for index,path in enumerate(nx.all_simple_paths(T,u,y)):
            color = positions.index(path[-2])
            prices = []
            for a,b in zip(path,path[1:]):
                low = rng.randint(2,30)
                prices.append([low,low+1] if (a+b)%3 else [low])
            # The pair on the last link has one terminal incidence.
            for option in product(*prices):
                physical = [u]
                for j,(a,b) in enumerate(zip(path,path[1:])):
                    n_int = option[j]-1
                    physical.extend((a,b,s) for s in range(n_int))
                    physical.append(b)
                assert len(physical)==len(set(physical))
                assert positions.index(physical[-2][0])==color
                assert len(physical)-1==sum(option)
                count += 1
    alternating = [set(range(c,500,2)) for c in (0,1)]
    assert alternating[0]|alternating[1]==set(range(500))
    assert all(not any(i+1 in S for i in S) for S in alternating)
    return count


def metric(G,x,y,cut):
    H = G.copy()
    H.add_edge(x,y)
    H.remove_nodes_from(cut)
    A = G.subgraph(set(G)-cut-{x,y})
    d = dict(nx.all_pairs_shortest_path_length(A))
    tests = 0
    for a,b in combinations(H,2):
        if not nx.has_path(H,a,b):
            continue
        P = nx.shortest_path(H,a,b)
        uses_marker = (x,y) in zip(P,P[1:]) or (y,x) in zip(P,P[1:])
        last = None
        for i,v in enumerate(P):
            if v in (x,y):
                last = None
                continue
            if last is None:
                last = i
            assert d[P[last]][v]==i-last
            tests += int(uses_marker and last<i)
    return tests


def markers():
    total = 0
    for _ in range(60):
        G = nx.cycle_graph(17)
        for j in range(2):
            a,b = rng.sample(range(17),2)
            G.add_edge(a,b)
        x,y = rng.choice(list(nx.non_edges(G)))
        cut = set(rng.sample(sorted(set(G)-{x,y}),rng.randrange(4)))
        total += metric(G,x,y,cut)
    return total


if __name__=="__main__":
    print("Within-route assignments preserving a last label",colors())
    print("Segment distances on marker-using geodesics",markers())
