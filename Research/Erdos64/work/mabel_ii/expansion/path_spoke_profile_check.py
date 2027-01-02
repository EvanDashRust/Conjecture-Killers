"""Exact ordering, threshold and physical-star incidence checks."""
from fractions import Fraction as F
from itertools import product
import networkx as nx


def ranks():
    small=large=0
    for k in range(2,61):
        for z in range(8):
            for r in range(1,k):
                M=set(range(r-1,k))
                assert len(M)>=2
                missed=set(range(k))-M
                assert z+len(missed)==z+r-1
                small+=1
                if k>=13 and r>=6:large+=1
    return small,large


def levels():
    calls=0
    for lam,R,C in product([F(1,12),F(1,10**4),F(1,7)],range(1,11),[3,29,10**6]):
        eps=lam/(5*R)
        theta=lam/(5*C)
        for z in range(9):
            D=int(8*(z+1)*C/lam)+1
            for k in [2,3,10,1000,int(20*theta*D),D]:
                r=min(k-1,int(theta*D))
                if r<1:continue
                assert r<k and eps*R*D+C*(1+z+r)<lam*D
                calls+=1
    return calls


def interior():
    count=0
    for h in range(13,201):
        for contaminations in range(5):
            k=(h+1)//2-contaminations
            assert k>=3
            assert min(k-1,100)>=2
            count+=1
    return count


def physical():
    tests=rot=0
    for G in nx.graph_atlas_g():
        if not 4<=len(G)<=6 or nx.node_connectivity(G)<3:continue
        for x in G:
            H=G.copy()
            H.remove_node(x)
            assert nx.is_biconnected(H)
            for a,b in H.edges:
                Fg=H.copy()
                Fg.remove_edge(a,b)
                routes=list(nx.all_simple_paths(Fg,a,b))
                used={frozenset(e) for r in routes for e in zip(r,r[1:])}
                assert used=={frozenset(e) for e in Fg.edges}
                cap=max(len(r)-1 for r in routes)
                for c,d in Fg.edges:
                    for p in nx.all_simple_paths(Fg,c,d):
                        if len(p)>2:
                            assert len(p)<=2*cap
                            rot+=1
                tests+=1
    return tests,rot


if __name__=="__main__":
    print("ranks and retained labels",*ranks())
    print("fixed threshold selections",levels())
    print("retained incidences",interior())
    print("through cores and genuine cycles",*physical())
