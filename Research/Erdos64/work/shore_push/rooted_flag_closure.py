"""Produce physical all-flag even carriers isolating single flags in a reciprocal pole."""

from collections import deque
import json,random,sys
from pathlib import Path
from reciprocal_smooth import physical_edge_set


def rooted(data):
    m=len(data['cols']);n=2*m;E=physical_edge_set(data);lab=data['xlabels']+data['ylabels'];cap=(2,m+2)
    assert cap not in E
    F={(x,y) for x,y in E if x<m<=y and lab[x]==lab[y]==4}|{cap}
    assert len({v for e in F for v in e})==2*len(F)
    H={v:set() for v in range(n)}
    for x,y in E-(F-{cap}):H[x].add(y);H[y].add(x)
    return E|{cap},sorted(F),H


def parity_tree(H,forbidden,ends):
    seen=set(forbidden);edges=set()
    for a in H:
        if a in seen:continue
        parent={a:None};stack=[a];seen.add(a);order=[]
        while stack:
            u=stack.pop();order.append(u)
            for v in H[u]:
                if v not in seen:seen.add(v);parent[v]=u;stack.append(v)
        for u in reversed(order):
            if u in ends:
                v=parent[u]
                if v is None:return None
                ends.symmetric_difference_update((u,v));edges.add(tuple(sorted((u,v))))
    assert not ends
    return edges


def run(path):
    d=json.loads(path.read_text());E,F,H=rooted(d);rng=random.Random(64138)
    witnesses=[]
    for f in F:
        x,y=f;others=set(F)-{f};ends={z for e in others for z in e};allowed=set(H)-ends
        cert=None
        for it in range(300):
            pq=deque([x]);pr={x:None}
            while pq and y not in pr:
                v=pq.popleft();ns=sorted(H[v]&allowed);rng.shuffle(ns)
                for u in ns:
                    if u not in pr:
                        pr[u]=v
                        if it%2 and rng.random()<.65:pq.appendleft(u)
                        else:pq.append(u)
            if y not in pr:break
            rev=[y]
            while rev[-1]!=x:rev.append(pr[rev[-1]])
            route=rev[::-1];extra=parity_tree(H,set(route),set(ends))
            if extra is None:continue
            ring={tuple(sorted((u,v))) for u,v in zip(route,route[1:]+route[:1])};car=ring|others|extra
            assert car<=E and car&set(F)==set(F) and all(sum(v in e for e in car)%2==0 for v in H)
            assert not any(set(e)&set(route) for e in car-ring)
            cert={'flag':f,'isolated_cycle':route,'all_flag_carrier':sorted(car)};break
        witnesses.append(cert)
    print(path.name,'flags',len(F),'singletons extracted',sum(x is not None for x in witnesses))
    return {'source':path.name,'flags':F,'witnesses':witnesses}


if __name__=='__main__':
    for name in sys.argv[1:]:
        p=Path(name);v=run(p);p.with_name(p.stem+'_rooted_flags.json').write_text(json.dumps(v,separators=(',',':'))+'\n')
