"""Finite visibility, clipping and loss checks for ap_terminal.md."""
from itertools import combinations
from fractions import Fraction as F
import networkx as nx


def routes(H, u, v, x, y):
    # All x,y portions with the unused open component excised. A fresh
    # interior node denotes the chosen passage and must survive in full.
    J = H.copy()
    z = max(H) + 1
    J.add_edges_from([(x,z),(z,y)])
    J.remove_edge(u,v)
    return any(z in p for p in nx.all_simple_paths(J,u,v))


def contacts():
    total = many = common = 0
    for T in nx.graph_atlas_g():
        n = len(T)
        if n < 4 or min(dict(T.degree()).values()) < 3 or nx.node_connectivity(T)<3:
            continue
        for c in combinations(T,3):
            for W in nx.connected_components(T.subgraph(set(T)-set(c))):
                H = T.subgraph(set(T)-W).copy()
                f = {v:len(set(T[v])&W) for v in c}
                assert min(f.values()) >= 1
                for x in c:
                    ends = set(c)-{x}
                    if H.degree(x)<2 or f[x]>2 or any(f[y]!=1 for y in ends):
                        continue
                    assert nx.is_biconnected(H)
                    many += f[x]==2
                    for y in ends:
                        for u,v in H.edges:
                            if x in (u,v):
                                continue
                            assert routes(H,u,v,x,y)
                            total+=1
                            common+=y in (u,v)
    assert many and total>common>0
    return total,many,common


def clipped():
    count=0
    for k in range(2,35):
        for p in range(4*k,45*k):
            cells=(p+4*k-1)//(4*k)
            assert p>=2*k*cells
            for f in (1,2,9,47,333):
                pairs=500*f
                mass=pairs*F(p,cells*f)
                assert mass>=1000*k
                assert (1-96*k/mass)*mass>=k+2
                count+=1
    return count


def losses():
    # Use a deliberately worsening fixed-rank saving. Keep slack even when
    # this has to be iterated, disposing of fixed multiplicative factors.
    count=0
    for b in range(1,12):
        max_rounds=(b+1)*(1+(b+1)**2)+1
        margin=F(1,2)
        for _ in range(max_rounds):
            saving=margin/5
            new=min(margin,saving)/2
            assert 0<new<margin and new<saving
            margin=new
            count+=1
    return count


if __name__=="__main__":
    print("placements, double joint parts, common tips",*contacts())
    print("clipped price bounds",clipped())
    print("successive positive loss margins",losses())
