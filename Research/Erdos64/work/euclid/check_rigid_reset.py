"""Exhaustive small rigid tests and arithmetic for two omitted slots."""
from collections import Counter
from itertools import chain
from random import Random
import networkx as nx


def arm(g,s,t):
    cores = list(nx.biconnected_components(g))
    assert 1 <= len(cores) <= 2
    assert all(len(q) >= 3 for q in cores)
    if len(cores)==2:
        a,b = cores
        assert len(a & b) == 1
        assert (s in a-b and t in b-a) or (t in a-b and s in b-a)
    return nx.shortest_path(g,s,t)


def check(g,e,f,cnt):
    q = g.copy()
    q.remove_edges_from([e,f])
    bridges = list(nx.bridges(q))
    assert len(bridges)<=1 and nx.is_connected(q)
    if not bridges:
        seq = arm(q,*f)
        cnt["two blocks" if list(nx.articulation_points(q)) else "one block"]+=1
    else:
        a,b = bridges[0]
        q.remove_edge(a,b)
        s = nx.node_connected_component(q,f[0])
        t = set(q)-s
        assert f[1] in t and len(set(e)&s)==1
        if a in t:
            a,b = b,a
        assert a in s and b in t
        ends=[]
        for vs,x,y in [(s,f[0],a),(t,f[1],b)]:
            part = q.subgraph(vs)
            if len(vs)==1:
                assert x==y
                ends.append([x])
            else:
                assert nx.is_biconnected(part)
                assert len(set(chain(e,f,[a,b]))&vs)==3
                ends.append(nx.shortest_path(part,x,y))
        seq=ends[0]+ends[1][::-1]
        cnt["singleton" if min(len(s),len(t))==1 else "two shores"]+=1
    assert nx.is_simple_path(g,seq)
    assert seq[0]==f[0] and seq[-1]==f[1]
    assert all({u,v}!=set(e) for u,v in zip(seq,seq[1:]))


def arithmetic():
    rng=Random(1002)
    for _ in range(4000):
        k = rng.randint(1,60)
        ds = [rng.randint(1,10000) for _ in range(k)]
        ms = [2*d+2+(d+3)//2+rng.randint(1,1000) for d in ds]
        joins = rng.randint(0,k+1)
        a,b = sum(ds)+joins,sum(ms)+joins
        assert 10*(b-2*a)>=b
    print('Synthetic slot margin tests',4000)


if __name__ == '__main__':
    cnt=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<4 or min(dict(g.degree()).values())<3 or nx.node_connectivity(g)<3:
            continue
        used=False
        for e in g.edges():
            if any(g.degree(v)!=3 for v in e):
                continue
            used=True
            for f in g.edges():
                if e!=f:
                    check(g,e,f,cnt)
        cnt['skeletons']+=int(used)
    print('Atlas through order 7. Every cubic-ended marker and every other link.')
    print(sorted(cnt.items()))
    arithmetic()
