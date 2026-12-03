"""Close dyadic-free poles under arbitrary edge additions and new vertex stars."""
from argparse import ArgumentParser
from collections import Counter,deque
from itertools import combinations
import json
import ctypes as ct
from time import perf_counter

from live_boundary_joins import SMALL,BASE,canonical,code_graph

NATIVE=ct.CDLL(str(BASE/'pole_pair_paths.dll')) if (BASE/'pole_pair_paths.dll').exists() else None


def find_masks(g,cap):
    n=len(g)
    if NATIVE:
        masks=(ct.c_uint64*(n*n))();adj=(ct.c_uint64*n)(*(sum(1<<v for v in row) for row in g))
        NATIVE.all_paths(n,cap,adj,masks)
        return [masks[n*u:n*(u+1)] for u in range(n)]
    masks=[[0]*n for _ in g]
    for root in range(n):
        def visit(v,seen,depth):
            if v>root:masks[root][v]|=1<<depth
            if depth>=cap:return
            for w in g[v]:
                if not seen>>w&1:visit(w,seen|1<<w,depth+1)
        visit(root,1<<root,0)
    return masks


def grow(g,limit,maximum,ears=False):
    n=len(g);low={i for i,a in enumerate(g) if len(a)==2}
    d=len(low);powers=set(1<<i for i in range(2,(n+1).bit_length()));banned1={p-1 for p in powers};banned2={p-2 for p in powers}
    cl=[set(range(n))-{i} for i in range(n)];edges=[set(range(n))-{i}-set(r) for i,r in enumerate(g)]
    masks=find_masks(g,n-1 if ears else max(banned1));bad1=sum(1<<v for v in banned1);bad2=sum(1<<v for v in banned2)
    for root in range(n):
        for v in range(root+1,n):
            mask=masks[root][v]
            if mask&bad1:edges[root].discard(v);edges[v].discard(root)
            if mask&bad2:cl[root].discard(v);cl[v].discard(root)
    for u,ns in enumerate(edges):
        for v in ns:
            if v>u:
                nxt=[set(r) for r in g];nxt[u].add(v);nxt[v].add(u)
                yield nxt,('edge',u,v)
    if n>=maximum:return
    def clique(selected,choices):
        if len(selected)>=2 and d-len(low.intersection(selected))+(len(selected)==2)<=limit:
            nxt=[set(r) for r in g]+[set(selected)]
            for u in selected:nxt[u].add(n)
            yield nxt,('star',*selected)
        for i in sorted(choices):
            yield from clique(selected+(i,),{v for v in choices&cl[i] if v>i})
    yield from clique((),set(range(n)))
    if ears:
        # A closed ear has just one existing endpoint and creates a new cycle.
        for u in range(n):
            for v in range(u,n):
                saved=len({u,v}&low)
                for inner in range(2,min(limit-d+saved,maximum-n)+1):
                    length=inner+1
                    if (u==v and length&(length-1)==0) or any(masks[u][v]>>(p-length)&1 for p in (4,8,16,32,64) if p>=length):continue
                    nxt=[set(r) for r in g]+[set() for _ in range(inner)]
                    route=[u,*range(n,n+inner),v]
                    for a,b in zip(route,route[1:]):nxt[a].add(b);nxt[b].add(a)
                    yield nxt,('ear',u,v,inner)


def run(limit,maximum,cap,ears=False,resume=None):
    started=perf_counter();q=deque();seen={};seeds=set();stats=Counter()
    extra=[]
    if ears:
        for s in range(3,limit+1):
            if s&(s-1):extra.append(canonical([{(v-1)%s,(v+1)%s} for v in range(s)]))
    for token in set(SMALL)|set(extra):
        g=code_graph(token);s=canonical(g);q.append(s);seen[s]=None;seeds.add(s)
    target=BASE/f'live_pole_growth_{limit}_{maximum}{"_ears" if ears else ""}.json'
    if resume is not None:
        seen=json.loads(target.read_text());q=deque(list(seen)[resume:])
        for token,parent in seen.items():
            if parent is not None:
                g=code_graph(token);stats[len(g),sum(len(r)==2 for r in g)]+=1
    exhausted=True
    while q:
        seed=q.popleft();g=code_graph(seed)
        for nxt,move in grow(g,limit,maximum,ears):
            can=canonical(nxt)
            if can in seen:continue
            seen[can]=(seed,move);q.append(can);d=sum(len(r)==2 for r in nxt);stats[len(nxt),d]+=1
            if d<=2:print('NEW DEFICIENT GRAPH',d,can,seen[can],flush=True)
            if len(seen)>=cap:exhausted=False;break
        if not exhausted:break
        if len(seen)%1000==0:print('pending',len(seen),len(q),round(perf_counter()-started,2),flush=True)
    print('done','states',len(seen),'queue',len(q),'exhausted',exhausted,'new',sorted(stats.items()),'seconds',round(perf_counter()-started,2),flush=True)
    target.write_text(json.dumps(seen)+'\n')


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--ports',type=int,default=3);ap.add_argument('--order',type=int,default=40);ap.add_argument('--cap',type=int,default=25000)
    ap.add_argument('--ears',action='store_true')
    ap.add_argument('--resume',type=int)
    args=ap.parse_args();run(args.ports,args.order,args.cap,args.ears,args.resume)
