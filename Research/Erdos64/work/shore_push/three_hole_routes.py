"""Independent physical cycle checker for single- and three-spoke omissions."""
from pathlib import Path
from collections import Counter
import json


def rail_edges(order,hole,doubled):
    start=order.index(hole)
    rail=order[start+1:]+order[:start]
    need_prev=0
    edges=[]
    for i,u in enumerate(rail):
        take=1+int(u in doubled)-need_prev
        if take not in (0,1) or (i+1==len(rail) and take):
            return None
        if take:
            edges.append((u,rail[i+1]))
        need_prev=take
    return edges


def physical(red,blue,x,y,z=None):
    same=x==y
    assert same==(z is None)
    a=rail_edges(red,x,[] if same else [y,z])
    b=rail_edges(blue,y,[] if same else [x,z])
    if a is None or b is None:
        return None
    n=len(red)
    adj=[[] for _ in range(2*n)]
    def join(u,v):
        adj[u].append(v)
        adj[v].append(u)
    for u,v in a:
        join(u,v)
    for u,v in b:
        join(n+u,n+v)
    for i in red:
        if i not in (x,y,z):
            join(i,i+n)
    assert all(len(v)==(0 if i in (x,n+y) else 2) for i,v in enumerate(adj))
    unseen={i for i,v in enumerate(adj) if v}
    cycles=[]
    while unseen:
        cur=min(unseen);start=cur
        last=-1;path=[]
        while True:
            unseen.remove(cur)
            path.append(cur)
            nxt=next(u for u in adj[cur] if u!=last)
            last,cur=cur,nxt
            if cur==start:
                break
        cycles.append(path)
    return cycles


def verify(path,red,blue):
    n=len(red)
    assert len(path)==len(set(path))
    rim=[{frozenset((v,o[(i+1)%n])) for i,v in enumerate(o)} for o in (red,blue)]
    mates={frozenset((red[0],red[-1])),frozenset((blue[0]+n,blue[-1]+n))}
    edges={frozenset((u,v)) for u,v in zip(path,path[1:]+path[:1])}
    for edge in edges:
        u,v=sorted(edge)
        if u//n==v//n:
            assert frozenset((u%n,v%n)) in rim[u//n]
        else:
            assert v==u+n
    return len(mates&edges)


if __name__=='__main__':
    here=Path(__file__).parent
    data=json.loads((here/'matched_hole_probe_32_43175.json').read_text())
    blue=data['blue'];red=list(range(len(blue)))
    assert set(blue)==set(red) and all((v-i)%2==0 for i,v in enumerate(blue))
    hits=[]
    for h in red:
        cycles=physical(red,blue,h,h)
        assert sorted(map(len,cycles))==sorted(data['spectra'][h])
        for path in cycles:
            mates=verify(path,red,blue)
            if len(path)&(len(path)-1)==0:
                hits.append((h,len(path),mates))
    print('all single-hole physical dyadics:',hits)
    assert hits==[(50,128,0)]
    found=None
    for x in red:
        for y in red:
            if x==y or (x-y)%2:
                continue
            for z in red:
                if z in (x,y):
                    continue
                cycles=physical(red,blue,x,y,z)
                if cycles and len(cycles)==1 and verify(cycles[0],red,blue)==2:
                    found=(x,y,z,cycles[0])
                    break
            if found: break
        if found: break
    assert found and len(found[3])==128
    x,y,z,path=found
    (here/'three_hole_cycle.json').write_text(json.dumps(
        dict(blue=blue,x=x,y=y,z=z,cycle=path),separators=(',',':'))+'\n')
    print('two-mate cycle:',len(path),'missing red and blue sites',x,y,'additional unused spoke',z)
