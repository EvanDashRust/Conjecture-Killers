"""Compare actual simple-cycle multisets before and after every small repair."""
from collections import Counter
from itertools import combinations,product
from random import Random
import json
import networkx as nx

from repair import credit, maximum, transform


def spectrum(g):
    return Counter(map(len,nx.simple_cycles(g)))


def joint_test(g,counts):
    old=spectrum(g)
    low,free,links=credit(g)
    _,solution,A,B=maximum(g)
    assert len(A)-len(B)==len(low)-len(free)-len(solution)
    demands=set(low)-set(free)
    Hall=max(len(S)-len({v for x in S for v in links[x]})
             for i in range(len(demands)+1) for S in combinations(demands,i))
    assert Hall==len(A)-len(B)
    assert all(x not in c for c in nx.simple_cycles(g) for x in free)
    counts["graphs"]+=1
    counts["nonempty_credit_graphs"]+=bool(links.size())
    counts["free"]+=len(free)
    counts["matches"]+=len(solution)
    counts["several"]+=len(solution)>=2
    counts["adjacent_suppressions"]+=any(g.has_edge(u,v) for u,v in combinations(set(free)|set(solution),2))
    # Exercise every matching unless the synthetic highly symmetric systems
    # have more than 20 possible edges. In that case test a maximum matching.
    def matchings(names,used,taken):
        if not names:
            yield taken.copy()
            return
        u,*rest=names
        yield from matchings(rest,used,taken)
        for v in links[u]:
            if v in used:
                continue
            taken[u]=(v,links[u][v]["left"])
            yield from matchings(rest,used|{v},taken)
            del taken[u]
    new=[solution] if links.size()>20 else matchings(low,set(),{})
    for m in new:
        h=transform(g,free,m)
        assert spectrum(h)==old
        counts["cycle_multisets"]+=1
        counts["exact_repairs"]+=len(low)>=2 and len(low)-len(free)-len(m)<=1


def series(k,d,skeleton="diamond"):
    g=nx.Graph()
    last=None
    for i in range(k):
        x=0 if last is None else last
        a=3*i+1
        b=a+1
        y=b+1
        g.add_edges_from([(x,a),(x,b),(a,y),(b,y)])
        if skeleton=="diamond":
            g.add_edge(a,b)
        last=y
    nx.add_path(g,[0,*range(3*k+1,3*k+1+d),last])
    return g


def rails(counts):
    # Two retained rails from a three-side graph. End attachments are
    # single edges except at the selected high-end variants.
    for k1,k2 in product(range(1,4),repeat=2):
        for t1,t2 in product(range(2),repeat=2):
            j=nx.Graph()
            idx=2
            for k,a,b in ((k1,0,0),(k2,t1,t2)):
                s=0 if a else idx
                if not a:
                    idx+=1
                    j.add_edge(0,s)
                for i in range(k):
                    v,w=idx,idx+1
                    idx+=2
                    u=1 if (i==k-1 and b) else idx
                    idx+=int(u==idx)
                    j.add_edges_from([(s,v),(s,w),(v,w),(v,u),(w,u)])
                    s=u
                if not b:
                    j.add_edge(s,1)
            low,f,c=credit(j)
            # Every surviving bivalent end can spend every internal
            # diamond-to-diamond identification on either rail.
            assert len(low)==2-t1-t2
            for u in low:
                assert len(c[u])==k1+k2-2
            joint_test(j,counts)
            counts["rail_pairs"]+=1


def main():
    c=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_connected(g) or min(dict(g.degree).values())<2:
            continue
        joint_test(g,c)
    print("atlas",json.dumps(c,sort_keys=True))
    c=Counter()
    for k in range(2,6):
        for d in range(1,5):
            joint_test(series(k,d),c)
    rails(c)
    # A chain joining two cycles gives suppressible bivalents off cycles.
    for k in range(1,5):
        joint_test(nx.barbell_graph(4,k),c)
    # Nontrivial side attachment at a split vertex.
    g=series(3,2)
    nx.add_cycle(g,[3,30,31])
    joint_test(g,c)
    assert c["several"] and c["exact_repairs"] and c["free"] and c["adjacent_suppressions"]
    print("splits",json.dumps(c,sort_keys=True))


if __name__=="__main__":
    main()
