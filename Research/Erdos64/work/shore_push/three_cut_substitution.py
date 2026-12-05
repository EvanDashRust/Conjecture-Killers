"""Exact finite obstruction tests for physically substituting three-poles at vertices.

For exclusion, the four types use only path lengths common to all orientations.
An unrefuted labeling is a candidate for exact orientation checking.
"""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations
from collections import Counter

from check_primitive_torso import BASE, sites, unpack

SIZES=(1,3,7,15)
LO=(0,1,3,5)
HI=(0,2,6,14)


def cycles(graph, banned):
    """List undirected simple cycles, preserving their ordered physical edges."""
    def walk(s,path,used):
        for u in sites(graph[path[-1]] & ~banned):
            if u==s:
                if len(path)>=3 and path[1]<path[-1]:
                    yield tuple(path)
            elif u>s and not used>>u&1:
                yield from walk(s,path+[u],used|1<<u)
    for s in range(len(graph)):
        if not banned>>s&1:
            yield from walk(s,[s],1<<s)


@lru_cache(maxsize=None)
def forced(lo,hi,free):
    if not free:
        return (1 << max(2,(lo-1).bit_length())) <= hi
    return all(forced(lo+a,hi+b,free-1) for a,b in zip(LO,HI))


def atomic(graph):
    """Connected simple cubic input. Retain K4 and cyclically 4-edge-connected factors."""
    n=len(graph)
    for s in range(2,1<<(n-1)):
        if s.bit_count()<2:
            continue
        if sum((graph[v]&~s).bit_count() for v in sites(s))<=3:
            if s.bit_count() < n-1:
                return False
    return True


def labelings(graph, root, maximum, marked=None, removed=None):
    banned=1<<root if root is not None else 0
    support={}
    expandable=sum(1<<v for v in range(len(graph)) if graph[v].bit_count()==3 and not banned>>v&1)
    for path in cycles(graph,banned):
        if removed is not None and any({a,b}==set(removed) for a,b in zip(path,path[1:]+path[:1])):
            continue
        extra=int(marked is not None and any({a,b}==set(marked)
                  for a,b in zip(path,path[1:]+path[:1])))
        mask=sum(1<<v for v in path)&expandable
        length=len(path)+extra
        if forced(length,length,mask.bit_count()):
            return
        support[mask,length]=(length,length,mask.bit_count())
    active=list(support)
    available=expandable
    order=[]
    cells=list(support.values())
    while available:
        def score(v):
            hist=Counter((mask&available).bit_count() for mask,_ in active if mask>>v&1)
            return tuple(hist[i] for i in range(1,len(graph)+1))
        v=max(sites(available),key=score)
        order.append((v,[i for i,(mask,_) in enumerate(active) if mask>>v&1]))
        available ^= 1<<v
    assigned=[0]*len(graph)
    if root is not None:
        assigned[root]=-1
    counts=Counter()
    def rec(depth, size):
        counts['nodes']+=1
        if size+15*(len(order)-depth)<=maximum:
            return
        if depth==len(order):
            yield tuple(assigned)
            return
        v,indices=order[depth]
        before=[cells[i] for i in indices]
        for kind,(a,b) in enumerate(zip(LO,HI)):
            if any(forced(lo+a,hi+b,k-1) for lo,hi,k in before):
                continue
            for i,(lo,hi,k) in zip(indices,before):
                cells[i]=(lo+a,hi+b,k-1)
            assigned[v]=kind
            yield from rec(depth+1,size+SIZES[kind])
        for i,val in zip(indices,before):
            cells[i]=val
        assigned[v]=-1
    fixed=len(graph)-int(root is not None)-expandable.bit_count()
    yield from rec(0,fixed+int(marked is not None))


def run(n,maximum=25,limit=12,marked=False):
    counts=Counter()
    for token in (BASE/f'cub{n:02}.g6').read_bytes().splitlines():
        graph=unpack(token)
        if not atomic(graph):
            continue
        counts['atoms']+=1
        cases=((None,(u,v)) for u in range(n) for v in sites(graph[u]) if u<v) if marked else (
                (r,None) for r in range(n))
        for r,e in cases:
            counts['tests']+=1
            for assignment in labelings(graph,r,maximum,e):
                counts['unresolved']+=1
                if counts['unresolved']<=limit:
                    print('candidate',token.decode(),r,e,assignment,flush=True)
    print('cap order',n,'marked',marked,'size threshold',maximum,dict(counts),flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('orders',nargs='+',type=int)
    p.add_argument('--maximum',type=int,default=25)
    p.add_argument('--marked',action='store_true')
    p.add_argument('--print-limit',type=int,default=12)
    args=p.parse_args()
    for n in args.orders:
        run(n,args.maximum,args.print_limit,args.marked)
