"""Small graph tests of the direct and repeated-arm residual budget."""
from collections import Counter

import networkx as nx


def trial(k, pair, counts):
    y,z,a,b = "y","z","a","b"
    core = list(range(k))
    g = nx.cycle_graph(k)
    g.add_edges_from([(a,b),(a,y),(b,y),(b,3)])
    if pair:
        g.add_edge(a,z)
    else:
        g.add_edge(a,0)
    price = k*k
    for v in core:
        if pair:
            g.add_edges_from([(v,k+v),(k+v,y),(k+v,z)])
            g[v][k+v]["price"] = price
        else:
            g.add_edge(v,y,price=price)
    assert nx.node_connectivity(g)>=3
    g.remove_edge(a,b)
    p = max(sum(g[u][v].get("price",1) for u,v in zip(path,path[1:]))
            for path in nx.all_simple_paths(g,a,b))
    d = p-2*price
    first = [a,z,k,0,1] if pair else [a,0,1]
    second = [b,3,4]
    assert set(first).isdisjoint(second)
    assert nx.is_simple_path(g,first) and nx.is_simple_path(g,second)
    assert len(first)+len(second)-2 <= d
    cut = set(first+second+[y])
    remainder = g.subgraph(set(g)-cut)
    for block in nx.connected_components(remainder):
        tips = [v for v in core if v in block]
        if not tips:
            continue
        for chosen,alternate in ((first,second),(second,first)):
            for w in set(chosen)&set(core):
                for x in set(tips)&set(g[w]):
                    for v in tips:
                        options = [[x]] if x==v else nx.all_simple_paths(remainder,x,v)
                        for path in options:
                            assert len(path)-1 <= d
                            center = [k+v,y,k+alternate[-1]] if pair else [y]
                            full = chosen[:chosen.index(w)+1]+path+center+alternate[::-1]
                            assert nx.is_simple_path(g,full)
                            assert sum(g[i][j].get("price",1)
                                       for i,j in zip(full,full[1:])) <= p
                            counts["through one sacrificed side" if pair else "direct"] += 1


if __name__ == "__main__":
    counts = Counter()
    for k in range(6,12):
        for pair in (True,False):
            trial(k,pair,counts)
    for name in sorted(counts):
        print(name,counts[name])
