"""Seek smaller cubic graphs without the first four dyadic lengths.

Each tested operation removes an edge's two endpoints, then reconnects
the four free incidences by a matching. Only cycles using a new edge
need be tested. Two-ended exact DFS searches for an old path of length
P-1 before adding the edge. Pairs of disjoint half-paths are certificates.
"""
import argparse,json,random
from pathlib import Path
from itertools import combinations


def creates(g,a,b,L):
    if L==1:return b in g[a]
    l=L//2;right=L-l
    def paths(v,depth,seen,forbid):
        if depth==0:
            yield v,seen;return
        seen|=1<<v
        for u in g[v]:
            if u!=forbid and not seen>>u&1:
                yield from paths(u,depth-1,seen,forbid)
    buckets={}
    for v,mask in paths(a,l,0,b):buckets.setdefault(v,[]).append(mask)
    for v,mask in paths(b,right,0,a):
        if any(not mask&s for s in buckets.get(v,())):return True
    return False


def pairings(stubs):
    if not stubs:yield ();return
    for i in range(1,len(stubs)):
        for rest in pairings(stubs[1:i]+stubs[i+1:]):yield ((stubs[0],stubs[i]),)+rest


def attempt(g,x,y,levels):
    A=list(g[x]-{y});B=list(g[y]-{x})
    h=[r-{x,y} for r in g];h[x]=set();h[y]=set()
    blocked=set()
    for ends in pairings(A+B):
        touched=[]
        for a,b in ends:
            key=min(a,b),max(a,b)
            if key in blocked or a==b or b in h[a]:break
            if any(creates(h,a,b,k-1) for k in levels):
                if not touched:blocked.add(key)
                break
            h[a].add(b);h[b].add(a);touched.append((a,b))
        if len(touched)==len(ends):
            active=[v for v,r in enumerate(h) if r]
            relabel={v:i for i,v in enumerate(active)}
            new=[{relabel[u] for u in h[v]} for v in active]
            assert all(len(r)==3 for r in new)
            return new,touched
        for a,b in touched:h[a].remove(b);h[b].remove(a)


def run(src,out,seed,cap,distant):
    if src.suffix=='.g6':
        from pole_covers import graph6,bits
        g=[set(bits(r)) for r in graph6(src.read_text().strip())]
    else:g=[set(r) for r in json.loads(src.read_text())['adj']]
    levels=[1<<j for j in range(2,cap.bit_length())];rng=random.Random(seed);hist=[]
    while True:
        edges=list(combinations(range(len(g)),2)) if distant else [(u,v) for u,row in enumerate(g) for v in row if u<v];rng.shuffle(edges)
        for trial,(u,v) in enumerate(edges):
            step=attempt(g,u,v,levels)
            if step:
                g,links=step;hist.append([u,v,links]);print('order',len(g),'trial',trial+1,flush=True)
                out.write_text(json.dumps(dict(order=len(g),source=src.name,seed=seed,steps=hist,adj=[sorted(r) for r in g])))
                break
        else:
            print('no further adjacent pair reduction at order',len(g),flush=True);return


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--seed',type=int,default=64370)
    ap.add_argument('--cap',type=int,default=32);ap.add_argument('--all-pairs',action='store_true')
    a=ap.parse_args();run(a.source,a.out,a.seed,a.cap,a.all_pairs)
