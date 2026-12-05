"""Four-socket matching transfer for a two-vertex slice of a cubic graph of cutwidth five."""
from argparse import ArgumentParser
from collections import defaultdict
from itertools import permutations

from four_socket_rungs import PAIRS,MATCH,canonical,relabel

EMPTY=9
LINK=[(p,) for p in PAIRS]+MATCH+[()]
TILES={
 'rung':((0,8),(1,9),(8,9),(8,4),(9,5),(2,6),(3,7)),
 'neck':((0,8),(1,8),(8,9),(9,4),(9,5),(2,6),(3,7)),
 'fork':((0,8),(8,4),(8,5),(1,9),(2,9),(9,6),(3,7)),
}


def components(edges):
    adj=defaultdict(list)
    for a,b in edges:
        adj[a].append(b)
        adj[b].append(a)
    out=[]
    left=set(adj)
    while left:
        comp={left.pop()}
        stack=list(comp)
        while stack:
            for u in adj[stack.pop()]:
                if u in left:
                    left.remove(u)
                    comp.add(u)
                    stack.append(u)
        out.append(comp)
    return adj,out


def rules(edges):
    answer=set()
    for mask in range(1,1<<len(edges)):
        used=[e for i,e in enumerate(edges) if mask>>i&1]
        adj,parts=components(used)
        if any(len(adj[i]) not in (0,2) for i in (8,9)):
            continue
        ends={j for j in range(8) if adj[j]}
        segments=[tuple(sorted(p&ends)) for p in parts]
        if any(len(t)!=2 for t in segments):
            continue
        count=sum(bool(adj[i]) for i in (8,9))
        for k,old in enumerate(LINK):
            if {j for m in old for j in m}!={j for j in ends if j<4}:
                continue
            _,assembled=components([*old,*segments])
            ports=sorted(tuple(sorted(v-4 for v in piece if 4<=v<8)) for piece in assembled)
            if ports==[()]:
                answer.add((-1,k,count))
            elif all(len(p)==2 for p in ports):
                answer.add((LINK.index(tuple(ports)),k,count))
    return sorted(answer)


def search(bound,depth,names):
    cap=(1<<(bound+1))-1
    powers=sum(1<<(1<<k) for k in range(2,bound.bit_length()))
    profiles=[]
    for name in names:
        ed=TILES[name]
        raw=rules(ed)
        orientations=set()
        for p in permutations(range(4)):
            perm=(*relabel(p),EMPTY)
            # Two old sockets sharing a physical endpoint may not feed one fresh vertex twice.
            coll=tuple(sorted(PAIRS.index(tuple(sorted((p[i],p[j])))) for i,j in PAIRS
                              if any((i,h) in ed and (j,h) in ed for h in (8,9))))
            orientations.add((coll,tuple(sorted((o,perm[k],n) for o,k,n in raw))))
        profiles+=list(orientations)
    states={(0,)*9}
    print('bound',bound,'tiles',names,flush=True)
    for d in range(1,depth+1):
        nxt=set()
        for s in states:
            old=(*s,1)
            for coll,r in profiles:
                if any(s[j]&2 for j in coll):
                    continue
                new=[0]*9
                for o,k,n in r:
                    m=(old[k]<<n)&cap
                    if o<0:
                        if m&powers:
                            break
                    else:
                        new[o]|=m
                else:
                    nxt.add(canonical(new))
        print(d,len(nxt),flush=True)
        if not nxt or nxt==states:
            break
        states=nxt


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--bound',default=16,type=int)
    p.add_argument('--depth',default=15,type=int)
    p.add_argument('--tiles',nargs='+',default=list(TILES))
    args=p.parse_args()
    search(args.bound,args.depth,args.tiles)
