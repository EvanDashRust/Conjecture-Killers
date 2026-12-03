"""Certificates for alternate physical routes at every transverse attachment of a hexagon."""

from itertools import combinations, product
from math import gcd
import json
from honeycomb_unit_boxes import edge, face_at, neighbors


def disjoint(starts, ends, sites, blocked):
    cap={}
    adj={}
    def new(u,v):
        cap[u,v]=1
        cap[v,u]=0
        adj.setdefault(u,[]).append(v)
        adj.setdefault(v,[]).append(u)
    for x in sorted(sites):
        new((x,0),(x,1))
        for y in neighbors(x):
            if y in sites and edge(x,y) not in blocked:
                new((x,1),(y,0))
    for v in starts:
        new('s',(v,0))
    for v in ends:
        new((v,1),'t')
    for _ in range(2):
        parents={'s':None}
        queue=['s']
        for u in queue:
            for v in adj[u]:
                if v not in parents and cap[u,v]:
                    parents[v]=u
                    queue.append(v)
            if 't' in parents:
                break
        if 't' not in parents:
            return None
        v='t'
        while v!='s':
            u=parents[v]
            cap[u,v]-=1
            cap[v,u]+=1
            v=u
    result=[]
    for s in starts:
        p=[s]
        while p[-1] not in ends:
            x=p[-1]
            ns=[y for y in neighbors(x) if y in sites and edge(x,y) not in blocked and cap[(x,1),(y,0)]==0]
            assert len(ns)==1 and ns[0] not in p
            p+=ns
        result.append(p)
    return result


def main():
    sites={(x,y) for x in range(1,18) for y in range(11)}
    ports=((1,0),(17,0))
    faces=(face_at(8,4),face_at(7,3))
    facesets=[{edge(x,y) for x,y in zip(f,f[1:]+f[:1])} for f in faces]
    assert len(facesets[0] & facesets[1])==1
    cases=[]
    for fi,fe in enumerate(facesets):
        for e,f in combinations(sorted(fe),2):
            for pe,pf in product((1,2),repeat=2):
                routes=[]
                for i,j in product((0,1),repeat=2):
                    if e[i]==f[j]:
                        continue
                    paths=disjoint(ports,(e[i],f[j]),sites,{e,f})
                    if not paths:
                        continue
                    assert not set(paths[0]) & set(paths[1])
                    assert {paths[0][-1],paths[1][-1]}=={e[i],f[j]}
                    for p in paths:
                        assert len(set(p))==len(p) and set(p)<=sites
                        assert all(y in neighbors(x) and edge(x,y) not in (e,f) for x,y in zip(p,p[1:]))
                    a=pe if i==0 else 3-pe
                    b=pf if j==0 else 3-pf
                    cost=3*sum(len(p)-1 for p in paths)+a+b
                    routes.append({'ends':(i,j),'leads':paths,'cost_without_chord':cost})
                choices=[(a,b) for a,b in combinations(routes,2) if (a['cost_without_chord']-b['cost_without_chord'])%3]
                assert choices,(fi,e,f,pe,pf)
                a,b=min(choices,key=lambda ab:(abs(ab[0]['cost_without_chord']-ab[1]['cost_without_chord']),max(x['cost_without_chord'] for x in ab)))
                delta=abs(a['cost_without_chord']-b['cost_without_chord'])
                assert gcd(6,delta) in (1,2)
                cases.append({'face_index':fi,'edges':(e,f),'midpoint_positions':(pe,pf),'routes':(a,b),'delta':delta})
    assert len(cases)==120
    print(json.dumps({'ports':ports,'faces':faces,'cases':cases},separators=(',',':')))


if __name__=='__main__':
    main()
