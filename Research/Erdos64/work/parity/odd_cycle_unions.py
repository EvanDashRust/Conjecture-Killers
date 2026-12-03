"""Enumerate connected subcubic unions of specified small odd cycles.

A new cycle meeting the old union shares an old edge: every old vertex
already has degree at least two and can acquire at most one new neighbor.
Use both orientations of every old edge and name fresh vertices in first
appearance order. Every intermediate union is a subgraph of the host.
"""
from pathlib import Path
import argparse,json,sys,time
sys.path.insert(0,str(Path(__file__).parents[1]/'reviewer'))
from live_boundary_joins import canonical,code_graph
from rung_paths import findcycle


def extensions(g,k,cap):
    n=len(g);tokens=set()
    def attempt(p,fresh):
        if len(p)==k:
            if p[-1]<n and p[0] not in g[p[-1]] and len(g[p[-1]])>=3:return
            h=[set(a) for a in g]+[set() for _ in range(fresh)]
            added=False
            for a,b in zip(p,p[1:]+p[:1]):
                if b not in h[a]:
                    if len(h[a])==3 or len(h[b])==3:return
                    h[a].add(b);h[b].add(a);added=True
            if not added:return
            token=canonical(h)
            if token in tokens:return
            tokens.add(token)
            hm=[sum(1<<v for v in r) for r in h]
            if any(findcycle(hm,1<<j) for j in range(2,min(len(h),cap).bit_length())):return
            yield token
            return
        u=p[-1]
        candidates=list(g[u]) if u<n else []
        if u>=n or len(g[u])+int(u<n and p[-2] not in g[u])<3:
            candidates.extend(i for i,row in enumerate(g) if len(row)<3 and (u>=n or i not in g[u]))
            candidates.append(n+fresh)
        for v in candidates:
            if v not in p:yield from attempt(p+[v],fresh+int(v==n+fresh))
    for a,row in enumerate(g):
        for b in row:yield from attempt([a,b],0)


def run(sizes,cap,limit,order,sec):
    start=time.monotonic();cur=[];seen=set();rows={};boundary=set();saturated=[]
    for k in sizes:
        t=canonical([{(i-1)%k,(i+1)%k} for i in range(k)]);cur.append(t);seen.add(t)
    q=0;status='exhausted'
    while q<len(cur):
        if len(cur)>limit or time.monotonic()-start>sec:status='unknown-limit';break
        t=cur[q];q+=1;g=code_graph(t);n=len(g)
        if max(map(len,g))==min(map(len,g))==3:saturated.append(t)
        rows[n]=rows.get(n,0)+1
        for k in sizes:
            for s in extensions(g,k,cap):
                if s in seen:continue
                seen.add(s)
                if len(code_graph(s))>order:boundary.add(s);continue
                cur.append(s)
    if boundary and status=='exhausted':status='unknown-order'
    return dict(sizes=sizes,cap=cap,status=status,visited=q,states=len(cur),max_seen=max(rows),by_order=rows,
                beyond=len(boundary),first_beyond=next(iter(boundary),None),saturated=saturated,examples=cur[:300])


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);ap.add_argument('--sizes',type=int,nargs='+',default=[3,5])
    ap.add_argument('--cap',type=int,default=32);ap.add_argument('--limit',type=int,default=20000);ap.add_argument('--order',type=int,default=45);ap.add_argument('--seconds',type=int,default=90)
    a=ap.parse_args();d=run(a.sizes,a.cap,a.limit,a.order,a.seconds);a.out.write_text(json.dumps(d))
    print({k:v for k,v in d.items() if k not in ('examples','saturated','first_beyond')},'cubic',len(d['saturated']))
