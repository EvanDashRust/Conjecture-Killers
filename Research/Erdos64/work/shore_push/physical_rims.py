"""Resolve literal paths around both real mates using their two five-leaf trees and physical rims."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import sys

from rooted_overlap import graph


def edge(u,v):
    return tuple(sorted([u,v]))


def decompose(d):
    m=len(d['cols'])
    lab=d['xlabels']+d['ylabels']
    s,t,gs=graph(d)
    adj=[u|v for u,v in zip(*gs)]
    adj[s].add(t);adj[t].add(s)
    selected={v for v,x in enumerate(lab) if x&4}
    ring={v:adj[v]&selected for v in selected}
    assert all(len(ns) in (0,2) for ns in ring.values())
    assert sum(not ns for ns in ring.values())==2
    rest={v for v in ring if ring[v]}
    rims=[]
    while rest:
        start=s if s in rest else min(rest)
        prev=t if start==s else max(ring[start])
        seq=[]
        v=start
        while v in rest:
            seq.append(v);rest.remove(v)
            w,=ring[v]-{prev}
            prev,v=v,w
        assert v==start
        rims.append(seq)
    assert rims[0][0]==s and rims[0][-1]==t
    on={v for row in rims for v in row}
    marked={edge(0,1),edge(m,m+1)}
    for a,b in marked:
        adj[a].add(b);adj[b].add(a)
    off={v:{w for w in ns if not(v in on and w in on)} for v,ns in enumerate(adj)}
    todo={v for v,ns in off.items() if ns}
    trees=[];chords=[]
    while todo:
        start=min(todo)
        comp=[start];todo.remove(start)
        for u in comp:
            for w in off[u]&todo:
                comp.append(w);todo.remove(w)
        leaves=sorted(v for v in comp if v in on)
        assert all(len(off[v])==1 for v in leaves)
        assert sum(len(off[v]) for v in comp)==2*(len(comp)-1)
        ce={edge(u,v) for u in comp for v in off[u]}
        marks=ce&marked
        paths=[]
        for a,b in combinations(leaves,2):
            prev={a:None};q=[a]
            for v in q:
                for w in off[v]:
                    if w not in prev:
                        prev[w]=v;q.append(w)
            route=[b]
            while route[-1]!=a:
                route.append(prev[route[-1]])
            paths.append(tuple(reversed(route)))
        if not marks:
            assert len(paths)==1 and len(paths[0])==3
            chords.append(paths[0])
            continue
        assert len(marks)==1 and len(leaves)==5
        active=[p for p in paths if marks&{edge(u,v) for u,v in zip(p,p[1:])}]
        assert Counter(len(p)-1 for p in active)=={3:2,5:4}
        choices=[]
        for p in active:
            choices.append((p,))
            for q in paths:
                if set(p).isdisjoint(q):
                    choices.append((p,q))
        assert len(choices)==8
        trees.append((marks.pop(),choices))
    assert len(trees)==2 and len(on)==2*len(chords)+10
    return rims,chords,sorted(trees)


def arc_choices(rim,endpoints,linear):
    pos=[i for i,v in enumerate(rim) if v in endpoints]
    if not pos:return [([],[])]
    if len(pos)%2:return []
    n=len(rim)
    choices=[]
    for shift in range(1 if linear else 2):
        arcs=[];pairs=[]
        for j in range(0,len(pos),2):
            a=pos[(shift+j)%len(pos)]
            b=pos[(shift+j+1)%len(pos)]
            p=rim[a:b+1] if a<b else rim[a:]+rim[:b+1]
            arcs.append(p)
            pairs.append((p[0],p[-1]))
        choices.append((arcs,pairs))
    return choices


def circuits(rims,segments):
    ends=[v for p in segments for v in [p[0],p[-1]]]
    assert len(ends)==len(set(ends))
    S=set(ends)
    opts=[arc_choices(r,S,i==0) for i,r in enumerate(rims)]
    for states in product(*opts):
        adjacency={}
        for p in list(segments)+[p for arcs,_ in states for p in arcs]:
            for a,b in zip(p,p[1:]):
                adjacency.setdefault(a,set()).add(b)
                adjacency.setdefault(b,set()).add(a)
        assert all(len(ns)==2 for ns in adjacency.values())
        v=min(adjacency);start=v;prev=max(adjacency[v]);route=[]
        while True:
            route.append(v)
            w,=adjacency[v]-{prev}
            prev,v=v,w
            if v==start:break
        if len(route)==len(adjacency):
            yield route


def study(d):
    rims,chords,trees=decompose(d)
    witnesses={}
    tests=0
    for n in [0,1]:
        cnt=Counter()
        for l,r in product(trees[0][1],trees[1][1]):
            for extra in combinations(chords,n):
                tests+=1
                for cycle in circuits(rims,l+r+extra):
                    k=len(cycle)
                    cnt[k]+=1
                    if k&(k-1)==0:
                        witnesses.setdefault((n,k),dict(cycle=cycle,segments=l+r+extra))
        print('ordinary chords',n,'simple cycles',sum(cnt.values()),'dyadics',
              {k:v for k,v in sorted(cnt.items()) if k&(k-1)==0})
    return dict(rim_sizes=list(map(len,rims)),ordinary_chords=len(chords),tested_selections=tests,
                witnesses={str(k):v for k,v in sorted(witnesses.items())})


if __name__=='__main__':
    for name in sys.argv[1:]:
        source=Path(name)
        print(source.name)
        result=study(json.loads(source.read_text()))
        source.with_name(source.stem+'_physical_rims.json').write_text(json.dumps(result,indent=1)+'\n')
