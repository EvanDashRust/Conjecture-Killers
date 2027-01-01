"""Local controls for signed service, gap contact and minimum-support arguments."""
from collections import Counter
from itertools import combinations,product
from math import gcd, isqrt
from fractions import Fraction as F
from random import Random
import networkx as nx

counts=Counter()
rng=Random(822013)


def signed_gap(X):
    sums=sorted({x+y for x in X for y in X})
    return min(v-u for u,v in zip(sums,sums[1:])) if len(sums)>1 else 1000000


def menu_tests():
    for g in range(3,161):
        X={0,3*g,9*g+1}
        assert gcd(*X)==1 and signed_gap(X)>=g
        bad={0,3*g,6*g+1}
        assert min(v-u for u,v in combinations(sorted(bad),2))>=g
        assert signed_gap(bad)==1
        pos=sorted({u-v for u,v in product(X,X) if u>v})
        for triple in product(pos,repeat=3):
            for seq in product((1,2),repeat=3):
                a,b,c=[x+y for x,y in zip(triple,seq)]
                if a>b>c:
                    assert a-c>=g-1
                    counts["parallel_triples"]+=1
        counts["noncongruent_palettes"]+=1
    for a,b,c,d,w in product(range(1,9),repeat=5):
        # K4 with marker xy, entering lengths a,b, exiting c,d.
        X={a+c,b+d,a+w+d,b+w+c}
        diff={u-v for u,v in product(X,X)}
        g=signed_gap(X)
        assert w+a-b in diff and w+b-a in diff
        assert 2*w>=g
        if 2*max(a,b)<g:
            assert a==b and w in diff
            counts["rigid_small_entries"]+=1
        counts["rigid_comparisons"]+=1


def dirty_bound():
    for j in range(0,500):
        nodes,children=8*j+2,10*j+2
        extras=nodes+j+children+3*children+4*nodes
        assert extras <= 200*(j+1)
        counts["dirty_counts"]+=1
    for b in (2**40,10**15,2**80):
        assert F(4,isqrt(b)) < F(1,1000)
        g=b//2+1
        ratio=F(110,g)+F(200,isqrt(b))+F(200*6+2,b)
        assert ratio < F(1,10)
        counts["numeric_start_scales"]+=1


def check(g,x,y):
    paths=list(nx.all_simple_paths(g,x,y))
    lengths=sorted({len(p)-1 for p in paths})
    if len(lengths)<2:
        return
    distance=lengths[0]
    for a,b in zip(lengths,lengths[1:]):
        low=nx.Graph()
        for p in paths:
            if len(p)-1<=a:
                nx.add_path(low,p)
        rest=g.copy()
        rest.remove_edges_from(low.edges)
        rest.remove_nodes_from(list(nx.isolates(rest)))
        R=max(1,b-2*a+2,b-a-2*(a-distance))
        h=0
        for W in nx.connected_components(rest):
            H=rest.subgraph(W)
            labels=W&set(low)
            h+=len(labels)-1
            for u,v in combinations(labels,2):
                assert nx.shortest_path_length(H,u,v)>=R
                counts["separated_contacts"]+=1
                if R>b-2*a+2 and R>1:
                    counts["improved_separations"]+=1
        assert h==nx.number_of_edges(g)-len(g)+1 - (nx.number_of_edges(low)-len(low)+1) - (
             nx.number_of_edges(rest)-len(rest)+nx.number_connected_components(rest))
        counts["gap_supports"]+=1


def fixtures():
    for g in nx.graph_atlas_g():
        if not g or not nx.is_connected(g):
            continue
        if len(g)>=3:
            check(g,*rng.sample(sorted(g),2))
    for n in range(8,55):
        g=nx.path_graph(n)
        a,b=sorted(rng.sample(range(n),2))
        extra=rng.randint(3,n)
        nx.add_path(g,[a,*range(n,n+b-a+extra-1),b])
        check(g,0,n-1)


if __name__=="__main__":
    assert __debug__
    menu_tests()
    dirty_bound()
    fixtures()
    for k in sorted(counts):
        print(k,counts[k])
    print("PASS. Finite spectral and incidence identities only.")
