"""Randomized coherent layout controls, using the all-opening generator.
The input tests geometric disjointness and repeated-edge accounting only.
"""
from itertools import count
from contextlib import redirect_stdout
from io import StringIO
from random import Random
from collections import Counter,defaultdict
with redirect_stdout(StringIO()):
    from check_all_opening_moments import Node,trace,simple

rng=Random(71029)
cnt=Counter()


def edges(p):
    return {tuple(sorted((a,b))) for a,b in zip(p,p[1:])}


def test():
    nodes=[]
    root = Node(rng.randint(2,5),0,1,count(2),nodes)
    covered=set()
    first_open=set()
    new_min=set()
    total=0
    for v in nodes[::-1]:
        nbr=defaultdict(list)
        costs=v.wires["hi"]
        for j,P in enumerate(costs):
            x,y=P[0],P[-1]
            nbr[x].append((y,j))
            nbr[y].append((x,j))
        if v.m:
            child=next(w for w in v.hi_uses if w.p==v.m)
        tests=[P for x in nbr for P in simple(nbr,x)]
        rng.shuffle(tests)
        used=set()
        hits=set()
        for route in tests:
            sites, links=route
            if used.intersection(links) or hits.intersection(sites[1:-1]):
                continue
            used.update(links)
            hits.update(sites[1:-1])
            lo=trace(route,v.wires["lo"])
            inside=set(lo[1:-1])-set(v.path["lo"])
            assert inside.isdisjoint(new_min)
            new_min.update(inside)
            path=trace(route,costs)
            query=edges(path)
            value=len(query)
            if v.m and any(child in v.child[e] for e in links):
                old=edges(child.path["hi"])
                assert old <= query
                if old <= covered:
                    value-=v.m
                    cnt["repeated"]+=1

                else:
                    assert old.isdisjoint(covered)
                    new=set(child.path["hi"][1:-1])
                    assert new.isdisjoint(first_open)
                    first_open.update(new)
                    cnt["first"]+=1
            total+=value
            covered.update(query)
            assert len(covered)<=total
            cnt["requests"]+=1
            if rng.random()<.25:
                break
        cnt["nodes"]+=1

for _ in range(95):
    test()
for key in sorted(cnt):
    print(key,cnt[key])
