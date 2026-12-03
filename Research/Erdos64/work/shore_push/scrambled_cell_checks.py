"""Compare actual simple circuits and the three four-port transition choices."""

import argparse
from collections import defaultdict
from itertools import combinations, product
import json
from pathlib import Path


def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))


def tile(p):
    n = len(p)
    rail = {edge(x,x+1) for x in range(2*n-1) if x!=n-1}
    rungs = {edge(x,n+y) for x,y in enumerate(p)}
    choices = [(0,0,rail)]
    for i,j in combinations(range(n),2):
        y,z = sorted((p[i],p[j]))
        remove = {edge(x,x+1) for x in range(i,j)}
        remove |= {edge(n+x,n+x+1) for x in range(y,z)}
        add = {edge(i,n+p[i]),edge(j,n+p[j])}
        choices.append((1 if p[i]>p[j] else 2,len(remove)-2,(rail-remove)|add))
    return choices,rail|rungs


def circuit(edges):
    g=defaultdict(list)
    for x,y in edges:
        g[x].append(y)
        g[y].append(x)
    assert all(len(v)==2 for v in g.values())
    root=min(g)
    path=[root]
    last,u=root,min(g[root])
    while u!=root:
        path.append(u)
        x,y=g[u]
        last,u=u,y if x==last else x
    return path if len(path)==len(g) else None


def configuration(p,word):
    n=len(p)
    names=sorted(set(word))
    assert names==list(range(len(names))) and all(word.count(i)==2 for i in names)
    ports=[]
    seen=set()
    for x in word:
        left=2*n*x+(n if x in seen else 0)
        ports.append((left,left+n-1))
        seen.add(x)
    outside={edge(r,l) for (_,r),(l,_) in zip(ports,ports[1:]+ports[:1])}
    options,inner=tile(p)
    def shift(edges,i):
        return {(a+2*n*i,b+2*n*i) for a,b in edges}
    graph=set(outside)
    menus=[]
    for i in names:
        own=shift(inner,i)
        assert not graph&own
        graph.update(own)
        menus.append([(t,d,shift(e,i)) for t,d,e in options])
    def join(picks):
        edges=set(outside)
        for i,j in enumerate(picks):
            edges.update(menus[i][j][2])
        assert edges<=graph
        return circuit(edges)
    return menus,join


def rank(rows):
    rows=rows[:]
    out=0
    for j in range(len(rows)):
        pivot=next((i for i in range(out,len(rows)) if rows[i]>>j&1),None)
        if pivot is not None:
            rows[pivot],rows[out]=rows[out],rows[pivot]
            for i in range(out+1,len(rows)):
                if rows[i]>>j&1:
                    rows[i]^=rows[out]
            out+=1
    return out


def cross(word,x,y):
    a,b=[i for i,v in enumerate(word) if v==x]
    c,d=[i for i,v in enumerate(word) if v==y]
    return (a<c<b) != (a<d<b)


def calibrate():
    p=(1,3,0,2)
    test_words=((0,1,2,0,1,2),(0,1,2,2,1,0),(0,1,0,2,1,2))
    reports=[]
    for word in test_words:
        menus,join=configuration(p,word)
        size=len(menus)
        safe=[]
        zeros=[0]*size
        for i,menu in enumerate(menus):
            states=set()
            for j,(t,_,_) in enumerate(menu[1:],1):
                step=zeros[:]
                step[i]=j
                if join(step):
                    states.add(t)
            assert len(states)==1
            safe.append(states.pop())
        lengths=set()
        total=0
        for picks in product(*(range(len(opts)) for opts in menus)):
            indices=[i for i,j in enumerate(picks) if j]
            rows=[sum((int(cross(word,i,k)) if k!=i else int(menus[i][picks[i]][0]==safe[i]))<<b
                      for b,k in enumerate(indices)) for i in indices]
            c=join(picks)
            assert bool(c)==(rank(rows)==len(indices))
            if c:
                assert len(c)==2*len(p)*size-sum(menus[i][j][1] for i,j in enumerate(picks))
                lengths.add(len(c))
            total+=1
        reports.append(dict(word=word,choices_checked=total,connected_lengths=sorted(lengths)))
    # Each tile sees both intervals once. The switched cycle keeps every exterior edge.
    word=(0,1,2,3,4,5,6,7,3,5,0,6,1,4,7,2)
    menus,join=configuration(p,word)
    picks=[0]*len(menus)
    for i,j in combinations(range(len(menus)),2):
        for x,y in product(range(1,7),repeat=2):
            picks[i],picks[j]=x,y
            c=join(picks)
            if c and len(c)==60:
                break
        else:
            picks[i]=picks[j]=0
            continue
        break
    assert c and len(c)==60
    # Square-free tile defeating equality of losses between the two alternatives.
    q=(4,6,2,7,0,5,1,3)
    opts,_=tile(q)
    losses=[sorted({d for t,d,_ in opts if t==a}) for a in (1,2)]
    assert all(min(s)>0 for s in losses) and not set(losses[0])&set(losses[1])
    return dict(calibrations=reports,permutation=p,
                scrambled_witness=dict(word=word,picks=picks,cycle=c),
                disjoint_two_rung_menus=dict(permutation=q,losses=losses))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check',type=Path)
    args=ap.parse_args()
    data=json.dumps(calibrate(),indent=2)
    if args.check:
        assert json.loads(data)==json.loads(args.check.read_text())
        print('Verified 1,029 paired-routing tests and the 60-edge physical witness.')
    else:
        print(data)
