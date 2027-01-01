"""Guard the square exception and the terminal congruence charges."""
from collections import Counter
from itertools import combinations
from math import gcd
import networkx as nx


count=Counter()


def has_square(g):
    return any(len(set(g[u])&set(g[v]))>=2 for u,v in combinations(g,2))


def charge(g,x,y):
    a=len(g)-2
    assert a>0
    d=sum(g.degree(z)==2 for z in g if z not in (x,y))
    lengths=sorted({len(p)-1 for p in nx.all_simple_paths(g,x,y)})
    step=gcd(*(v-lengths[0] for v in lengths))
    sq=has_square(g)
    count["completed networks"]+=1
    if step not in (1,2):
        count["congruent"]+=1
        assert d
        if step not in (3,4):
            assert a<=15*d-10
            count["larger modulus"]+=1
        if not sq:
            assert a<=11*d-8
            count["square free"]+=1
    return lengths


def grow(H,steps):
    g=nx.path_graph(H+1)
    c,d=0,H
    for j in range(1,steps+1):
        a,b=len(g),len(g)+1
        g.add_edges_from([(a,c),(b,c),(a,d),(b,d)])
        c,d=a+2,b
        g.add_edge(a,c)
        if H==4:
            d=b+2
            g.add_edge(d,b)
        h=g.copy()
        h.add_edge(c,d)
        assert nx.is_biconnected(h)
        assert len(g)==H+1+j*H and has_square(g)
        assert sum(g.degree(i)==2 for i in g if i not in (c,d))==H-1
        if j<=9:
            assert charge(g,c,d)==list(range(H,H*(j+1)+1,H))
        count["nested square stages"]+=1
    return g,c,d


def actual():
    for H in (3,4):
        g,x,y=grow(H,30)
        assert len(g)-2>15*(H-1)-10
        assert len(g)-2>11*(H-1)-8
        # Independent gluing on the six edges of a K4. Check every
        # physical cycle, separating internal from spanning usages.
        f,x,y=grow(H,1)
        base=nx.complete_graph(4)
        exp=nx.Graph()
        exp.add_nodes_from(base)
        for u,v in base.edges:
            labels={i:(u,v,i) for i in f}
            labels[x],labels[y]=u,v
            exp.add_edges_from((labels[s],labels[t]) for s,t in f.edges)
        assert nx.is_biconnected(exp)
        assert sum(exp.degree(i)==2 for i in exp)==6*(H-1)
        lengths=set()
        for cycle in nx.simple_cycles(exp):
            m=len(cycle)
            k=sum(i in base for i in cycle)
            if k>=2:
                assert m%H==0
                lengths.add(m)
                count["external simple cycles"]+=1
            else:
                assert m<=len(f)
                count["internal simple cycles"]+=1
        assert max(lengths)==8*H
        count["external lengths"]+=len(lengths)


def transitions():
    # Test all uncharged pairs (R/P), with the possible intervening S.
    for h in range(3,500):
        for a in (0,1):
            for b in (0,1):
                for steps in range(3):
                    if a==b==0 and not steps:
                        continue
                    # type 0 is P, type 1 is R.
                    compatible=(1+b+steps-(1-a))%h==0
                    if compatible:
                        assert (a,b,h,steps) in [(1,1,3,1),(1,1,4,2),
                                                 (1,0,3,2),(0,1,3,2)]
                        count["exceptional unary pairs"]+=1
                    count["residue transitions"]+=1


if __name__=="__main__":
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_connected(g):
            continue
        for x,y in combinations(g,2):
            h=g.copy()
            h.add_edge(x,y)
            if nx.is_biconnected(h):
                charge(g,x,y)
    actual()
    transitions()
    for a,b in sorted(count.items()):
        print(a,b)
