"""Integer and fractional checks on prescribed triples and sharp cut examples.
For small hosts derive admissibility from simple cycle enumeration only.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random

import networkx as nx
import numpy as np
from scipy.optimize import linprog

from check_graphs import circuits, mask_edges, bitlist, three_connected


def bound(m):
    return m-2 if m%3==0 else m-3


def quotient(m):
    # Start with three copies of an edge or a doubled triangle with one
    # single side. Replace chosen cubic vertices by triangles.
    g = nx.MultiGraph()
    if m%3==2:
        g.add_edges_from([(0,1)]*2+[(0,2)]*2+[(1,2)])
    else:
        g.add_edges_from([(0,1)]*3)
    while g.number_of_edges()+3<=m:
        v = min(x for x in g if g.degree[x]==3)
        a = max(g)+1
        new = list(range(a,a+3))
        nbr = [y for x,y in g.edges(v)]
        g.remove_node(v)
        nx.add_cycle(g,new)
        g.add_edges_from(zip(nbr,new))
    return g


def sharp(m):
    q = quotient(m)
    g = nx.Graph()
    f = []
    cycles = {x:[] for x in q}
    for i,(x,y) in enumerate(q.edges()):
        cycles[x].append(2*i)
        cycles[y].append(2*i+1)
        f.append((2*i,2*i+1))
    g.add_edges_from(f)
    for c in cycles.values():
        nx.add_cycle(g,c)
    if m%3==1:
        old = [x for x in g[0] if x!=1]
        a,b = len(g),len(g)+1
        g.remove_edges_from((0,x) for x in old)
        g.add_edges_from([(a,old[0]),(b,old[1]),(0,a),(0,b),(a,b)])
        f.append((a,b))
    assert len(g)==2*m and g.number_of_edges()==3*m
    assert set(dict(g.degree).values())=={3}
    assert nx.node_connectivity(g)==3 and nx.is_perfect_matching(g,f)
    # Direct removal in the simple host, no appeal to the contraction.
    cuts = 0
    for tr in combinations(f,3):
        g.remove_edges_from(tr)
        cuts += not nx.is_connected(g)
        g.add_edges_from(tr)
    assert cuts==bound(m), (m,cuts,bound(m))
    return cuts


def brute_pack(m, good):
    rows = [sum(1<<i for i in triple) for triple in good]
    bits = {0}
    for _ in range(m//3):
        nxt = set(bits)
        for w in bits:
            nxt.update(w|v for v in rows if not v&w)
        bits = nxt
    exact = max(v.bit_count() for v in bits)//3
    if not rows:
        return exact, Fraction(0)
    a = np.array([[(mask>>i)&1 for mask in rows] for i in range(m)])
    opt = linprog(-np.ones(len(rows)),A_ub=a,b_ub=np.ones(m),method='highs')
    assert opt.success
    p = [Fraction(float(x)).limit_denominator(50000) for x in opt.x]
    d = [Fraction(-float(x)).limit_denominator(50000) for x in opt.ineqlin.marginals]
    assert min(p+d)>=0 and sum(p)==sum(d)
    for i in range(m):
        assert sum(p[j] for j,tr in enumerate(good) if i in tr)<=1
    for tr in good:
        assert sum(d[j] for j in tr)>=1
    return exact,sum(p)


def atlas_pack():
    rng = Random(80471)
    counts = Counter()
    for g in nx.graph_atlas_g():
        if not three_connected(g):
            continue
        es=mask_edges(g)
        good={tr for c in circuits(g,es) for tr in combinations(bitlist(c),3)}
        for m in range(4,min(11,len(es))+1):
            for _ in range(2):
                sample = sorted(rng.sample(range(len(es)),m))
                possible = [tr for tr in combinations(range(m),3)
                            if tuple(sample[i] for i in tr) in good]
                delta = max(Counter(u for i in sample for u in es[i]).values())
                a,b = brute_pack(m,possible)
                target = min(Fraction(m,3),m-delta)
                if m==4 and delta<=2 and len(possible)<4:
                    counts["four"]+=1
                    target = 1
                assert a==min(m//3,m-delta)
                assert b==target, (es,sample,delta,b,target)
                counts["lp"]+=1
                counts["int_gap"]+=a!=b
    return dict(sorted(counts.items()))


def test_four_exception():
    # In a larger graph take all three independent cut edges plus one
    # more independent edge. The opposite edge has unit capacity.
    g = nx.truncated_tetrahedron_graph()
    es = mask_edges(g)
    gcs = circuits(g,es)
    found = 0
    for tr in combinations(range(len(es)),3):
        mask = sum(1<<i for i in tr)
        if any(c&mask==mask for c in gcs):
            continue
        for a in range(len(es)):
            if len({v for i in tr+(a,) for v in es[i]})!=8:
                continue
            f = mask|1<<a
            assert all((c>>a)&1 for c in gcs if (c&f).bit_count()>=3)
            assert sum(any(c & h==h for c in gcs)
                       for h in [f^(1<<i) for i in tr+(a,)])==3
            found+=1
    assert found>0
    return found


if __name__=="__main__":
    assert __debug__
    counts=[sharp(m) for m in range(3,32)]
    print("Simple cubic sharpness m=3..31, cut counts",counts)
    print("Exact prescribed-triple packings from atlas cycles",atlas_pack())
    print("Four-edge fractional exceptions on truncated tetrahedron",test_four_exception())
