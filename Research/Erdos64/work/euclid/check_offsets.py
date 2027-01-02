"""Actual cycles in mixed hub closures, contact shadows, and local guard tests."""
from fractions import Fraction
from itertools import product,combinations,permutations
from collections import Counter
import json
import networkx as nx
from offsets import build,formula,ispower,evaluate,sat


def check(g,t,c):
    t=sorted(t)
    cs,rec=formula(g,t)
    shadow={k for k,sets in rec.items() if sets}
    n=0
    found=False
    for row in product((0,1),repeat=len(t)):
        sign=dict(zip(t,row))
        H=build(g,t,sign)
        ok=H is not None and not any(ispower(len(p)) for p in nx.simple_cycles(H))
        assert evaluate(cs,sign)==ok
        c["assignments"]+=1
        c["bad_degree"]+=H is None
        c["valid_fold"]+=ok
        found |= ok
        if H is not None:
            n+=1
            if not any((x,y,sign[x]+sign[y]) in shadow for x,y in combinations(t,2)):
                assert ok
            if ok and any((x,y,sign[x]+sign[y]) in shadow for x,y in combinations(t,2)):
                c["interior_mask_matters"]+=1
    assert found==(sat(cs) is not None)
    if not found and all(nx.shortest_path_length(g,x,y)>=3 for x,y in combinations(t,2)):
        weight=sum(Fraction((2 if r==1 else 1),2**(2+len(q)))
                   for (x,y,r),sets in rec.items() for q in sets)
        assert weight>=1
        c["weight"]+=1
    c["systems"]+=1
    c["models"]+=found
    if t:
        c["mask_records"]+=sum(len(a) for a in rec.values())


def run():
    c=Counter()
    for g in nx.graph_atlas_g():
        t=[v for v in g if g.degree(v)==2]
        if len(t)<3 or not nx.is_connected(g) or any(ispower(len(k)) for k in nx.simple_cycles(g)):
            continue
        check(g,t,c)
    for n in range(8,26):
        g=nx.path_graph(n)
        for stride in (2,3,4):
            t=list(range(1,n-1,stride))[:6]
            if len(t)>=3:
                check(g,t,c)
        if not ispower(n):
            g.add_edge(n-1,0)
            check(g,list(range(0,n,3))[:6],c)
    # Four stubs on a two-sided passage. Exhaust arbitrary branch lengths.
    for lens in product(range(1,5),repeat=4):
        G=nx.Graph()
        G.add_edge(0,1)
        curr=2
        t=[]
        for j,d in enumerate(lens):
            p=[j//2,*range(curr,curr+d+1)]
            nx.add_path(G,p)
            curr+=d+1
            t.append(p[-2])
        check(G,t,c)
        for triple in combinations(t,3):
            check(G,triple,c)
    assert c["weight"] and c["interior_mask_matters"] and c["valid_fold"]
    print("hub checks",json.dumps(c,sort_keys=True))
    local=Counter()
    # Test projection to a 0/1 seam height if no cross pair has any flags.
    for L,R in product(range(8),repeat=2):
        pairs={(0,1):L,(2,3):R}
        for triple in combinations(range(4),3):
            f=next(p for p in pairs if set(p).issubset(triple))
            blocked=all(pairs[f]>>(z[f[0]]+z[f[1]]) & 1
                        for z in product((0,1),repeat=4))
            assert blocked==(pairs[f]==7)
            local["triple_tests"]+=1
    print("local tests",json.dumps(local,sort_keys=True))


if __name__=="__main__":
    run()
