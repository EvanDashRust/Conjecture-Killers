"""Injective allocations at each owner. No graph degree claim about a test host."""
from collections import Counter
from itertools import combinations, product
from random import Random
import json
import networkx as nx


def allocate(sizes,k):
    assert max(sizes)<=k and sum(sizes)>=3*k
    off=0
    incidence=nx.Graph()
    for i,s in enumerate(sizes):
        for j in range(s):
            incidence.add_edge(i,-1-(off+j)%k)
        off+=s
    assert all(incidence.degree(i)==s for i,s in enumerate(sizes))
    assert all(incidence.degree(-1-j)>=3 for j in range(k))
    return incidence


def shortest_cycle(g):
    def walk(source):
        pred={source:None}
        depth={source:0}
        queue=[source]
        for v in queue:
            for y in g[v]:
                if y not in depth:
                    pred[y]=v
                    depth[y]=depth[v]+1
                    queue.append(y)
                elif pred[v]!=y:
                    yield (depth[v]+depth[y]+1,v,y)
    return min((z for v in g for z in walk(v)), default=(float("inf"),None,None))


def girth_switch(g,goal):
    deg=dict(g.degree())
    count=0
    while True:
        old,a,b=shortest_cycle(g)
        if old>=goal:
            break
        if a<0:
            a,b=b,a
        near=nx.multi_source_dijkstra_path_length(g,{a,b},cutoff=old,weight=None)
        other=next(((u,v) for u,v in g.edges() if u not in near and v not in near),None)
        if other is None:
            return False,count
        x,y=other
        if x<0:
            x,y=y,x
        g.remove_edges_from([(a,b),(x,y)])
        assert nx.shortest_path_length(g,a,b)>=old-1
        g.add_edges_from([(a,y),(x,b)])
        assert dict(g.degree())==deg and all((u<0)!=(v<0) for u,v in g.edges())
        for u,v in ((a,y),(x,b)):
            g.remove_edge(u,v)
            if nx.has_path(g,u,v):
                assert nx.shortest_path_length(g,u,v)+1>old
            g.add_edge(u,v)
        count+=1
    assert nx.girth(g)>=goal
    return True,count


def cycle_check(incidence,counts):
    # A separate private graph for each owner, with optional returns to
    # another foot of the same actual label. Every cross-owner cycle should
    # project to a closed trail using distinct owner-color incidences.
    g=nx.Graph()
    home={}
    for i in (v for v in incidence if v>=0):
        names=sorted(incidence[i])
        for j,x in enumerate(names):
            a,b=1000+100*i+2*j,1001+100*i+2*j
            home[a]=home[b]=i
            g.add_edges_from([(a,b),(b,x),(a,x)])
            if j:
                g.add_edge(a-1,a)
    bound=nx.girth(incidence)//2
    for c in nx.simple_cycles(g):
        owners={home[x] for x in c if x in home}
        if len(owners)<2:
            continue
        visits=[]
        for idx,x in enumerate(c):
            if x>=0:
                continue
            v=home[c[idx-1]]
            w=home[c[(idx+1)%len(c)]]
            if v!=w:
                visits.extend([(v,x),(w,x)])
            else:
                counts["aligned"]+=1
        assert visits and len(visits)==len(set(visits))
        proj=nx.Graph()
        proj.add_edges_from(visits)
        assert nx.is_connected(proj) and all(deg%2==0 for _,deg in proj.degree)
        assert len(owners)>=bound
        counts["cross_cycles"]+=1


def main():
    counts=Counter()
    for k in range(2,6):
        for n in range(3,7):
            for sizes in product(range(2,k+1),repeat=n):
                if sum(sizes)<3*k:
                    continue
                g=allocate(sizes,k)
                counts["allocations"]+=1
                counts["unequal"]+=len(set(sizes))>1
    rng=Random(647)
    for k in (2,3,4):
        for copies in (4,7,10):
            n=3*copies
            g=allocate([k]*n,n*k//3)
            passed,steps=girth_switch(g,6)
            counts["switches"]+=steps
            counts["girth6"]+=passed
    for k in (2,3):
        for j in range(6):
            n=60
            choices=[rng.choice([2,k]) for _ in range(n-3)]
            sizes=choices+[2,2,2+(-sum(choices))%3]
            g=allocate(sizes,sum(sizes)//3)
            passed,steps=girth_switch(g,8)
            counts["switches"]+=steps
            counts["girth8"]+=passed
    assert counts["girth6"] and counts["girth8"]
    for sizes,k in [([2,2,2],2),([3,3,3],3),([2,3,2,2],3)]:
        cycle_check(allocate(sizes,k),counts)
    # Three-regular on the hub side, two-regular on owners, girth six.
    f=nx.Graph()
    for i,(x,y) in enumerate(combinations(range(-4,0),2)):
        f.add_edges_from([(i,x),(i,y)])
    cycle_check(f,counts)
    assert counts["cross_cycles"] and counts["aligned"]
    print("injection and trail",json.dumps(counts,sort_keys=True))


if __name__=="__main__":
    main()
