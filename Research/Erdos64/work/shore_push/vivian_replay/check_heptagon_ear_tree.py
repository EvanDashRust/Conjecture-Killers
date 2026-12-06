"""Validate a local completion refutation by weighted OLD-contact ears, independent of its generator."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
import gzip
import sys


def edge_key(g):
    return tuple(sorted((u,v) for u,ns in enumerate(g) for v in ns if u<v))


def expected_children(g, site, largest_dyadic=32, frozen=(), pole=None):
    n=len(g)
    assert len(g[site])==2
    base=tuple(tuple((v,1) for v in nbr) for nbr in g)
    ports=[u for u,row in enumerate(g) if (len(row)==2 or u==pole) and u not in frozen]
    bad={3,4,5,6}
    power=8
    while power<=min(n+5,largest_dyadic):
        bad.add(power)
        power*=2

    @lru_cache(None)
    def spectra(a,b,ear_list):
        # Compress already-added private ears to true weighted parallel edges.
        graph=[list(row) for row in base]
        for u,v,size in ear_list:
            graph[u].append((v,size))
            graph[v].append((u,size))
        support=0
        stack=[(a,1<<a,0)]
        bound=max(bad)-1
        while stack:
            u,visited,cost=stack.pop()
            if u==b:
                support|=1<<cost
                continue
            for v,size in graph[u]:
                if cost+size<=bound and not visited>>v&1:
                    stack.append((v,visited|1<<v,cost+size))
        return support

    @lru_cache(None)
    def allowed(a,b,size,ears):
        if size==1 and b in g[a]:
            return False
        tabu=sum(1<<(k-size) for k in bad if k>=size)
        return not spectra(min(a,b),max(a,b),ears)&tabu

    outer=set()
    def finish(ears):
        fresh=n
        new=[]
        for u,v,size in ears:
            for _ in range(size-1):
                new.append(tuple(sorted((u,fresh))))
                u=fresh
                fresh+=1
            new.append(tuple(sorted((u,v))))
        outer.add(tuple(sorted(new)))

    def visit(u,visited,occupied,used,ears):
        if used==6:
            if u in g[site]:
                finish(ears)
            return
        if used:  # The first edge out of the deficient site is the new incidence.
            for v in g[u]:
                if not visited>>v&1:
                    visit(v,visited|1<<v,occupied,used+1,ears)
        if u!=pole and (len(g[u])!=2 or occupied>>u&1 or u in frozen):
            return
        # Ordinary old sites have one spare incidence. At the pole a new ear may
        # immediately follow another fresh ear. The visited mask still enforces
        # a single visit to the pole on the physical seven-cycle.
        for v in ports:
            if visited>>v&1 or v==u or occupied>>v&1:
                continue
            for size in range(1,7-used):
                if allowed(u,v,size,ears):
                    visit(v,visited|1<<v,occupied|1<<u|1<<v,used+size,ears+((u,v,size),))
    visit(site,1<<site,0,0,())
    return outer


def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'heptagon_theta_closure.json'
    data=gzip.decompress(path.read_bytes()) if path.suffix=='.gz' else path.read_bytes()
    proof=json.loads(data.decode('utf-8-sig'))
    nodes=proof['nodes']
    root=nodes[0]['g']
    if proof['root']=='theta':
        expect=[[2,3,7],[2,6,10],[0,1],[0,4],[3,5],[4,6],[5,1],[0,8],[7,9],[8,10],[9,1]]
    elif proof['root'] in ('cycle','C7','heptagon','seven','ring','ring-bivalent-0','pole-full'):
        expect=[[(u-1)%7,(u+1)%7] for u in range(7)]
    else:
        raise ValueError(f"unknown root {proof['root']}")
    assert edge_key(root)==edge_key(expect)
    pole=0 if proof['root']=='pole-full' else None
    largest_dyadic=64 if pole is not None else 32
    counts=Counter()
    radii=[0,0,0,0]
    seen=set()
    queue=[(0,0)]
    for i,depth in queue:
        assert i not in seen
        seen.add(i)
        node=nodes[i]
        g=node['g']
        assert all(2<=len(a) and (len(a)<=3 or u==pole) and len(set(a))==len(a) and u not in a and
                   all(0<=v<len(g) and u in g[v] for v in a) for u,a in enumerate(g))
        old=set(edge_key(g))
        for index,origins in enumerate(([0],list(range(len(root))))):
            dist={v:0 for v in origins}
            todo=list(origins)
            for u in todo:
                for v in g[u]:
                    if v not in dist:
                        dist[v]=dist[u]+1
                        todo.append(v)
            assert len(dist)==len(g)
            radii[2*index]=max(radii[2*index],dist[node['site']])
            radii[2*index+1]=max(radii[2*index+1],max(dist.values()))
        got=[]
        for j in node['children']:
            assert 0<=j<len(nodes)
            nxt=nodes[j]['g']
            keys=set(edge_key(nxt))
            assert old<keys and len(nxt)>=len(g)
            got.append(tuple(sorted(keys-old)))
            queue.append((j,depth+1))
        frozen=(0,) if proof['root']=='ring-bivalent-0' else ()
        assert all(len(g[v])==2 for v in frozen) and node['site'] not in frozen
        assert node['site']!=pole
        expected=expected_children(g,node['site'],largest_dyadic=largest_dyadic,frozen=frozen,pole=pole)
        assert len(got)==len(set(got)) and set(got)==expected,(i,len(expected),len(got))
        counts[depth]+=1
    assert len(seen)==len(nodes)
    print('root',proof['root'],'all exact physical child sets validated at',len(nodes),'nodes')
    print('nodes by root distance',dict(sorted(counts.items())),'dead leaves',sum(not v['children'] for v in nodes))
    print('max physical distance to chosen site / any old site from root 0 and root union:',radii)
    print('only forbidden new simple cycle lengths: 3,4,5,6,8,16,32'+(',64' if largest_dyadic==64 else ''))


if __name__=='__main__':
    main()
