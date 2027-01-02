"""Check longest prefixes against through maxima in small networks."""
from itertools import combinations
import networkx as nx


def tests():
    tested = longer = split = 0
    for G in nx.graph_atlas_g():
        if not 2<=len(G)<=6 or not nx.is_connected(G):
            continue
        for x,b in combinations(G,2):
            H = G.copy()
            H.add_edge(x,b)
            if len(H)>2 and not nx.is_biconnected(H):
                continue
            transits = list(nx.all_simple_paths(G,x,b))
            M = max(map(len,transits))-1
            for u,v in combinations(H,2):
                P = max(nx.all_simple_paths(G,u,v), key=len)
                Q = nx.shortest_path(H,u,v)
                assert len(Q)-1 <= 2*M
                hits = [i for i,w in enumerate(P) if w in Q]
                assert hits[0]==0 and hits[-1]==len(P)-1
                for i,j in zip(hits,hits[1:]):
                    a,c = sorted((Q.index(P[i]),Q.index(P[j])))
                    if c-a+j-i != 2:
                        assert c-a+j-i<=2*M
                    split += 1
                assert len(P)-1<=4*M*M
                longer += len(P)-1>M
                tested += 1
    return tested,longer,split


if __name__ == '__main__':
    print('pair trials, paths exceeding through price, sections',*tests())
