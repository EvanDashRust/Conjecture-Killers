"""Physical box wiring for a weighted brick-wall strip. No third-party dependencies."""

import json


def neighbors(v):
    x, y = v
    return [(x-1, y), (x+1, y), (x, y+(1 if (x+y)%2 == 0 else -1))]


def edge(u,v):
    return tuple(sorted((u,v)))


def face_at(x,y):
    assert (x+y)%2 == 0
    return ((x,y),(x+1,y),(x+2,y),(x+2,y+1),(x+1,y+1),(x,y+1))


def edge_set(cycle):
    return {edge(u,v) for u,v in zip(cycle,cycle[1:]+cycle[:1])}


def path_around(e, face):
    u,v=e
    p=face.index(u)
    face=face[p:]+face[:p]
    if face[1]==v:
        face=(u,)+tuple(reversed(face[1:]))
    assert face[-1]==v and len(face)==6
    return face


def two_paths(sources, sinks, allowed):
    # Unit vertex-capacity max flow for two starts and two distinct target sites.
    flow={}
    adj={}
    def add(u,v):
        adj.setdefault(u,[]).append(v)
        adj.setdefault(v,[]).append(u)
        flow[u,v]=1
        flow[v,u]=0
    origin, target='source','target'
    for v in sorted(allowed):
        add((v,0),(v,1))
        for w in neighbors(v):
            if w in allowed:
                add((v,1),(w,0))
    for v in sources:
        add(origin,(v,0))
    for v in sinks:
        add((v,1),target)
    for _ in range(2):
        prev={origin:None}
        queue=[origin]
        for u in queue:
            for v in adj[u]:
                if v not in prev and flow[u,v]:
                    prev[v]=u
                    queue.append(v)
            if target in prev:
                break
        if target not in prev:
            return None
        v=target
        while v!=origin:
            u=prev[v]
            flow[u,v]-=1
            flow[v,u]+=1
            v=u
    paths=[]
    for s in sources:
        p=[s]
        while p[-1] not in sinks:
            u=p[-1]
            moves=[v for v in neighbors(u) if v in allowed and flow[(u,1),(v,0)]==0]
            assert len(moves)==1 and moves[0] not in p
            p.extend(moves)
        paths.append(p)
    return paths


def main():
    # A translate by any even horizontal shift reproduces the identical physical chart.
    width,height=18,11
    sites={(x,y) for x in range(1,width) for y in range(height)}
    ports=((1,0),(width-1,0))
    faces=[face_at(x,y) for x in range(1,width-2) for y in range(height-1) if (x+y)%2==0]
    middle=face_at(8,4)
    others=[]
    for i in (0,1,3):
        e=edge(middle[i],middle[(i+1)%6])
        others.append(next(f for f in faces if f!=middle and e in edge_set(f)))
    rim=edge_set(middle)
    for f in others:
        rim ^= edge_set(f)
    assert len(rim)==16
    nodes=sorted({v for e in rim for v in e})
    cur=min(nodes)
    ordered=[cur]
    while len(ordered)<len(nodes):
        nxt=next(v for v in sorted(neighbors(cur)) if edge(cur,v) in rim and v not in ordered)
        ordered.append(nxt)
        cur=nxt
    assert edge_set(ordered)==rim and len(ordered)==16
    candidates=sorted({edge(v,w) for v in nodes for w in neighbors(v)})
    choices=[]
    for e in candidates:
        arcs=[path_around(e,f) for f in faces if e in edge_set(f)]
        assert len(arcs)==2
        theta=set(arcs[0]+arcs[1])
        found=None
        for s in arcs[0][1:-1]:
            for t in arcs[1][1:-1]:
                paths=two_paths(ports,(s,t), sites-theta|{s,t})
                if paths:
                    found=(s,t,paths)
                    break
            if found:
                break
        assert found is not None,e
        s,t,paths=found
        assert set(paths[0]).isdisjoint(paths[1])
        assert {p[-1] for p in paths}=={s,t}
        for p,start in zip(paths,ports):
            assert p[0]==start and len(set(p))==len(p) and not set(p[:-1]) & theta
            assert set(p)<=sites and all(v in neighbors(u) for u,v in zip(p,p[1:]))
        choices.append({'center':e,'arcs':arcs,'lead_paths':paths})
    print(json.dumps({'width':width,'height':height,'ends':ports,'rim':ordered,'routings':choices},separators=(',',':')))


if __name__=='__main__':
    main()
