"""Central rail transversal regression. The original Q may be met outside J."""
from itertools import combinations
from collections import Counter
import networkx as nx


stats = Counter()


def check(K, s, t, Q):
    assert nx.is_biconnected(K)
    P=K.copy()
    P.remove_node(t)
    blocks=list(nx.biconnected_components(P))
    for i,j in combinations(range(1,len(Q)-1),2):
        J=set(Q[i:j+1])
        R=P.subgraph(set(P)-{s})
        # Ears with arbitrary ends on J. Their first other Q site may
        # be the neighbor immediately preceding J via an actual Q edge.
        for u,v in combinations(Q[i:j+1],2):
            for p in nx.all_simple_paths(R.subgraph((set(R)-J)|{u,v}),u,v):
                if len(p)<3:
                    continue
                hits=[x for x in p[1:-1] if x in Q]
                if not hits:
                    continue
                y=hits[0]
                pair=Q[i-1:i+1] if Q.index(y)<i else Q[j:j+2]
                assert any(set(p+pair)<=B for B in blocks)
                stats["outside revisits"]+=1
                if p[1]==y and {p[0],y}==set(pair):
                    stats["first step a Q edge"]+=1
                else:
                    stats["cycle case"]+=1


if __name__ == "__main__":
    assert __debug__
    for n in range(5,10):
        Q=list(range(n))
        for x,y in combinations(range(1,n-1),2):
            if y<=x+1:
                continue
            G=nx.cycle_graph(n)
            G.add_edge(x,y)
            G.add_edges_from([(x,n),(n,y)])
            check(G,0,n-1,Q)
            check(G,n-1,0,Q[::-1])
    assert min(stats[k] for k in ("first step a Q edge","cycle case"))>0
    for k,v in sorted(stats.items()):
        print(k,v)
    print("PASS. Nonbridge membership only.")
