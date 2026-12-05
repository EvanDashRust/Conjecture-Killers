"""Test whether a three-connected skeleton with the six exact triangular banks can stay clean."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations

from planar_extremum_closure import CAP,POWER,add,below,choices,run as closure
from three_cut_substitution import BASE,atomic,cycles,sites,unpack


def test(g,states,root=None):
    turns=[s for st in states for s in choices(st)]
    banks=set(x for s in turns for x in s)
    @lru_cache(None)
    def forced(bits,l,n):
        if not (bits<<l)&POWER:
            return False
        return n==0 or all(forced(add(bits,x),l,n-1) for x in banks)
    rows=list(cycles(g,0 if root is None else 1<<root))
    adj=[list(sites(x)) for x in g]
    marked=[[] for _ in g]
    for i,w in enumerate(rows):
        for j,v in enumerate(w):
            missing=next(u for u in adj[v] if u not in (w[j-1],w[(j+1)%len(w)]))
            marked[v].append((i,adj[v].index(missing)))
    length=list(map(len,rows))
    nfree=length.copy()
    order=[]
    candidates=set(range(len(g)))-{root}
    while candidates:
        def score(v):
            h=Counter(nfree[k] for k,_ in marked[v])
            return tuple(h[i] for i in range(1,len(g)+1))
        v=max(candidates,key=score)
        candidates.remove(v)
        order.append(v)
        for k,_ in marked[v]:
            nfree[k]-=1
    nfree=length.copy()
    menu=[1]*len(rows)
    assign=[None]*len(g)
    paths=[]
    if root is not None:
        for a,b in combinations(adj[root],2):
            def routes(v,w):
                if v==b:
                    way=(root,*w,root)
                    steps=[]
                    for i,j,k in zip(way,way[1:],way[2:]):
                        skip=next(u for u in adj[j] if u not in (i,k))
                        steps.append((j,adj[j].index(skip)))
                    yield steps
                    return
                for u in adj[v]:
                    if u!=root and u not in w:
                        yield from routes(u,w+(u,))
            paths.append(list(routes(a,(a,))))
    def walk(t):
        if t==len(order):
            if root is not None:
                output=[]
                for pair in paths:
                    union=0
                    for seq in pair:
                        z=1
                        for v,j in seq:
                            z=add(z,assign[v][j])
                        union|=z<<(len(seq)-1)
                    output.append(union&CAP)
                out=tuple(sorted(output))
                if any(below(st,out) for st in states):
                    return None
                return out,tuple(assign)
            return tuple(assign)
        v=order[t]
        old=[menu[k] for k,_ in marked[v]]
        for k,_ in marked[v]:
            nfree[k]-=1
        for labels in turns:
            updated=[]
            for (k,j),x in zip(marked[v],old):
                y=add(x,labels[j])
                if forced(y,length[k],nfree[k]):
                    break
                updated.append(y)
            else:
                for (k,_),y in zip(marked[v],updated):
                    menu[k]=y
                assign[v]=labels
                r=walk(t+1)
                if r is not None:
                    return r
        for (k,_),x in zip(marked[v],old):
            nfree[k]+=1
            menu[k]=x
        return None
    return walk(0)


def run(orders,rooted):
    states=closure(6)
    for n in orders:
        i=0
        for token in (BASE/f'cub{n:02}.g6').read_bytes().splitlines():
            g=unpack(token)
            if not atomic(g):
                continue
            for root in (range(n) if rooted else (None,)):
                a=test(g,states,root)
                if a is not None:
                    print('new numerical return or host: confirm planarity',token.decode(),root,a,flush=True)
                    return
            i+=1
        print('order',n,'all',i,'atoms impossible',flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('orders',type=int,nargs='+')
    p.add_argument('--rooted',action='store_true')
    args=p.parse_args()
    run(args.orders,args.rooted)
