"""Exact three-socket transfer for actual two-site rung, neck and fork slices."""
from argparse import ArgumentParser
from itertools import combinations,permutations

PAIRS=list(combinations(range(3),2))
EMPTY=len(PAIRS)
LINK=[(p,) for p in PAIRS]+[()]
TILES={
    'rung': ((0,6),(1,7),(6,7),(6,3),(7,4),(2,5)),
    'neck': ((0,6),(1,6),(6,7),(7,3),(7,4),(2,5)),
    'fork': ((0,6),(6,3),(6,4),(1,7),(2,7),(7,5)),
}


def components(edges):
    adj={}
    for a,b in edges:
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    left=set(adj)
    groups=[]
    while left:
        group={left.pop()}
        search=list(group)
        for v in search:
            for w in adj[v]:
                if w in left:
                    group.add(w)
                    left.remove(w)
                    search.append(w)
        groups.append(group)
    return adj,groups


def rules(edges):
    out=set()
    for mask in range(1,1<<len(edges)):
        adj,groups=components([e for j,e in enumerate(edges) if mask>>j&1])
        if any(len(adj.get(i,[])) not in (0,2) for i in (6,7)):
            continue
        nsites=sum(i in adj for i in (6,7))
        parts=[set(v for v in g if v<6) for g in groups]
        if any(len(p)!=2 for p in parts):
            continue
        for k,old in enumerate(LINK):
            if {v for p in old for v in p}!={v for v in adj if v<3}:
                continue
            _,link=components(list(old)+[tuple(p) for p in parts])
            if len(link)!=1:
                continue
            tips=sorted(v-3 for v in link[0] if 3<=v<6)
            if not tips:
                out.add((-1,k,nsites))
            elif len(tips)==2:
                out.add((PAIRS.index(tuple(tips)),k,nsites))
    return sorted(out)


def search(bound,depth,tiles):
    cap=(1<<(bound+1))-1
    powers=sum(1<<(1<<k) for k in range(2,bound.bit_length()))
    trans=set()
    for name in tiles:
        ed=TILES[name]
        for p in permutations(range(3)):
            perm=[PAIRS.index(tuple(sorted((p[a],p[b])))) for a,b in PAIRS]+[EMPTY]
            coll=tuple(sorted(perm[i] for i,(a,b) in enumerate(PAIRS)
                              if any((a,x) in ed and (b,x) in ed for x in (6,7))))
            trans.add((coll,tuple((o,perm[k],n) for o,k,n in rules(ed))))
    states={(0,0,0)}
    print(f'cap={bound}, tiles={tiles}',flush=True)
    for t in range(1,depth+1):
        nxt=set()
        for s in states:
            old=(*s,1)
            for coll,rr in trans:
                if any(s[u]&2 for u in coll):
                    continue
                new=[0,0,0]
                for o,k,n in rr:
                    m=(old[k]<<n)&cap
                    if o<0:
                        if m&powers:
                            break
                    else:
                        new[o]|=m
                else:
                    nxt.add(tuple(sorted(new)))
        print(t,len(nxt),flush=True)
        if not nxt or nxt==states:
            return
        states=nxt


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--cap',type=int,default=16)
    p.add_argument('--depth',type=int,default=50)
    p.add_argument('--tiles',nargs='+',default=list(TILES))
    a=p.parse_args()
    search(a.cap,a.depth,a.tiles)
