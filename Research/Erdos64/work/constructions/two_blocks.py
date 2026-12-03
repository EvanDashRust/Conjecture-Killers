"""Join t pairs of ports of two (possibly noncubic) 3--6 terminal graphs.
For each pair choose either an edge or a vertex identification. A dyadic cycle
using two joins gives a sound incremental obstruction, even if more ports are
identified later. Surviving graphs are rebuilt and checked by exact DFS.
"""
from collections import Counter
from itertools import combinations
from fused import HERE, code_graph, dyadic, sumsets, has_dyadic, active_ports, tag

def profile(adj,ps):
    P=len(ps)
    lut={}
    for i,j in combinations(range(P),2):
        start,end=ps[i],ps[j]
        term={v:1<<p for p,v in enumerate(ps) if p not in (i,j)}
        through={}
        def walk(v,seen,n,mask):
            if v==end:
                through[mask]=through.get(mask,0)|(1<<n)
                return
            for w in adj[v]:
                if (seen>>w)&1==0:
                    walk(w,seen|(1<<w),n+1,mask|term.get(w,0))
        walk(start,1<<start,0,0)
        lut[i,j]=lut[j,i]=through
    return lut

def combine(g,h,ps,qs,links):
    parents=list(range(len(g)+len(h)))
    def rep(i):return parents[i]
    n=len(g)
    for i,j,d in links:
        if d==0:parents[n+qs[j]]=ps[i]
    labels={v:i for i,v in enumerate(sorted(set(parents)))}
    edges=[(a,b) for a,row in enumerate(g) for b in row if a<b]
    edges += [(n+a,n+b) for a,row in enumerate(h) for b in row if a<b]
    edges += [(ps[i],n+qs[j]) for i,j,d in links if d]
    adj=[set() for _ in labels]
    for a,b in edges:
        a,b=labels[rep(a)],labels[rep(b)]
        assert a!=b
        adj[a].add(b)
        adj[b].add(a)
    return adj

def collect():
    lib=[]
    for line in (HERE/'blocks.g6').read_text().splitlines():
        s,code=line.split()
        adj=code_graph(code)
        ps=active_ports(adj)
        lib.append((code,adj,ps,profile(adj,ps)))
    return lib

def run(g,h,stats,wins,goal=2):
    code,adj,ps,A=g
    code2,adj2,qs,B=h
    p,q=len(ps),len(qs)
    if abs(p-q)>goal:return
    for t in range((p+q-goal+1)//2,min(p,q)+1):
        needed=p+q-2*t
        if needed>goal:continue
        stats['templates']+=1
        # If one of the selected paths avoids every other port, no further
        # fusion can make its interiors collide with the other path.
        bad={}
        for i,k in combinations(range(p),2):
            for j in range(q):
                for l in range(q):
                    if j==l:continue
                    ca,cb=A[i,k],B[j,l]
                    anyA=0;anyB=0
                    for vals in ca.values():anyA|=vals
                    for vals in cb.values():anyB|=vals
                    safe=sumsets(ca.get(0,0),anyB)|sumsets(anyA,cb.get(0,0))
                    bad[i,k,j,l]=tuple(has_dyadic(safe<<d) for d in range(3))

        def recurse(sel,start,freeB):
            if len(sel)==t:
                stats['materialized']+=1
                graph=combine(adj,adj2,ps,qs,sel)
                ports=active_ports(graph)
                if len(ports)>goal or min(map(len,graph))<2:return
                if dyadic(graph):return
                record=(code,code2,sel,tuple(ports),tag(graph))
                if goal<=2 and len(wins)<20: print('survivor',record,flush=True)
                wins.append(record)
                return
            last=p-(t-len(sel))+1
            for i in range(start,last):
                for j in freeB:
                    for d in (0,1):
                        if any(bad[k,i,l,j][b+d] for k,l,b in sel):continue
                        recurse(sel+((i,j,d),),i+1,freeB-{j})
        recurse((),0,set(range(q)))

if __name__=='__main__':
    import time
    lib=collect()
    stats=Counter()
    wins=[]
    start=time.perf_counter()
    for i,g in enumerate(lib):
        for h in lib[i:]:run(g,h,stats,wins)
        if i%10==0:print('through',i,'of',len(lib),stats,'survivors',len(wins),'seconds',round(time.perf_counter()-start,2),flush=True)
    print('finished',stats,len(wins))
