"""Test the three-entrance rule for disjoint matched links.

The working graph can have cut vertices before the entrances are chosen.
All records here have explicit paths through actual extra sites.
"""
from itertools import combinations
from collections import Counter
from random import Random

import networkx as nx

rng=Random(510277)
cnt=Counter()


def check(g,records,extra):
    sites={v:i for i,r in enumerate(records) for v in r}
    assert len(sites)==sum(map(len,records))
    for i,r in enumerate(records):
        assert all(set(g[v])<=set(r) for v in r[1:-1])
    # Compute the actual two-deletion rank condition directly.
    cuts=set(g)
    robust=True
    for j in range(3):
        for loss in combinations(sorted(cuts),j):
            survive=set(g)-set(loss)
            seen=set()
            giant=set()
            for x in survive:
                if x in seen:
                    continue
                part={x}
                stack=[x]
                while stack:
                    v=stack.pop()
                    for z in g[v]:
                        if z in survive and z not in part:
                            stack.append(z)
                            part.add(z)
                seen.update(part)
                if len(part)>len(g)//2:
                    giant=part
                    break
            cnt["rank deletions"]+=1
            if not (set(sites)&giant and extra&giant):
                robust=False
                break
        if not robust:
            break
    # Split all vertices, allowing arbitrary contacts with any three
    # different exterior targets. Start weights can be any station.
    flow=nx.DiGraph()
    for v in g:
        flow.add_edge(2*v,2*v+1,capacity=1)
        for w in g[v]:
            flow.add_edge(2*v+1,2*w,capacity=4)
    for v in sites:
        flow.add_edge(-1,2*v,capacity=1)
    for v in extra:
        flow.add_edge(2*v+1,-2,capacity=1)
    val,used=nx.maximum_flow(flow,-1,-2,flow_func=nx.algorithms.flow.edmonds_karp)
    if not robust:
        cnt["outside rank condition"]+=1
        cnt["rank lost"]+=val<3
        return
    assert val>=3
    cnt["passed rank"]+=1
    cnt["with cut vertices"]+=not nx.is_biconnected(g)
    selected=[]
    all_sites=set()
    for v,w in used[-1].items():
        if not w or len(selected)==3:
            continue
        trail=[]
        while v!=-2:
            assert v%2==0
            trail.append(v//2)
            v=next(z for z,val in used[v+1].items() if val)
        last=max(j for j,u in enumerate(trail) if u in sites)
        t=trail[last:]
        assert t[-1] in extra and nx.is_simple_path(g,t)
        assert not (set(t)&all_sites)
        all_sites.update(t)
        i=sites[t[0]]
        assert t[0] in [records[i][0],records[i][-1]]
        selected.append((i,t))
    assert len(selected)==3 and len({i for i,_ in selected})>=2
    cnt["same link twice"]+=len({i for i,_ in selected})==2
    # Join two different chosen records at a fresh actual label with
    # two independent physical choices at each arm, and close once.
    for (i,a),(j,b) in combinations(selected,2):
        if i==j:
            continue
        h=g.copy()
        label=max(h)+1
        def visit(index,p,new):
            r=records[index]
            if p[0]==r[-1]:
                r=r[::-1]
            st=r[len(r)//2]
            approach=p[::-1][:-1]+r[:len(r)//2+1]
            h.add_edge(st,label)
            nx.add_path(h,[st,new,label])
            return [approach+[label],approach+[new,label]]
        s=visit(i,a,label+1)
        t=visit(j,b,label+2)
        close=label+3
        nx.add_path(h,[a[-1],close,b[-1]])
        sizes=set()
        for x in s:
            for y in t:
                cycle=x+y[-2::-1]+[close]
                assert nx.is_simple_path(h,cycle)
                assert cycle.count(label)==1 and h.has_edge(close,cycle[0])
                sizes.add(len(cycle))
                cnt["independent physical cycles"]+=1
        assert len(sizes)==3


if __name__=="__main__":
    for _ in range(220):
        m=rng.randint(10,16)
        k=rng.randint(2,min(4,m//2-1))
        regular=nx.Graph()
        regular.add_nodes_from(range(m))
        for i in range(1,m):
            regular.add_edge(i,rng.randrange(i))
        for i,j in combinations(range(m),2):
            if rng.randrange(6)==0:
                regular.add_edge(i,j)
        links=[]
        y=m
        candidates=list(range(m))
        rng.shuffle(candidates)
        for j in range(k):
            a,b=candidates[2*j:2*j+2]
            r=rng.randint(1,4)
            closed=[a]+list(range(y,y+r))+[b]
            y+=r
            nx.add_path(regular,closed)
            links.append(closed)
        check(regular,links,set(candidates[2*k:]))
    assert cnt["rank lost"] and cnt["with cut vertices"] and cnt["same link twice"]
    for x,y in sorted(cnt.items()):
        print(x,y)
