"""Exact search for a topological K4 with equal opposite path-pair sums.

We require this common sum p to be a power of two. Then all three
4-cycles of the quotient lift to simple 2p-cycles. A run checks p
whenever 3p-2 <= n, the size of any such subdivision. No pruning uses
knowledge of the graph's established cycle spectrum.
"""
from collections import defaultdict
from pathlib import Path
import argparse
import json
import time
from parity_search import graph6,bits


def cycles(adj,length,deadline):
    def dfs(start,path,mask):
        if time.monotonic()>deadline:
            raise TimeoutError
        if len(path)==length:
            if path[1]<path[-1] and adj[path[-1]]>>start&1:
                yield list(path)
            return
        for v in bits(adj[path[-1]]&~mask):
            if v>start:
                path.append(v)
                yield from dfs(start,path,mask|1<<v)
                path.pop()
    for v in range(len(adj)):
        yield from dfs(v,[v],1<<v)


def ears(adj,ring,p):
    positions={v:i for i,v in enumerate(ring)}
    def dfs(origin,path,mask):
        for v in bits(adj[path[-1]]&~mask):
            if v in positions:
                a,b=positions[origin],positions[v]
                if a<b and not (len(path)==1 and (b-a in (1,len(ring)-1))):
                    yield a,b,tuple(path+[v]),mask^(1<<origin)
            elif len(path)+1<p:
                path.append(v)
                yield from dfs(origin,path,mask|1<<v)
                path.pop()
    for v in ring:
        yield from dfs(v,[v],1<<v)


def verify(adj,p,routes):
    assert len(routes)==6 and all(len(path)>=2 for path in routes)
    branches={v for path in routes for v in (path[0],path[-1])}
    assert len(branches)==4
    lengths={}
    used=set(branches)
    for path in routes:
        a,b=path[0],path[-1]
        assert a!=b and all(adj[v]>>w&1 for v,w in zip(path,path[1:]))
        for v in path[1:-1]:
            assert v not in used
            used.add(v)
        pair=frozenset((a,b))
        assert pair not in lengths
        lengths[pair]=len(path)-1
    for e,l in lengths.items():
        assert l+lengths[frozenset(branches-e)]==p


def check(adj,p,seconds):
    deadline=time.monotonic()+seconds
    count=0
    try:
        for ring in cycles(adj,2*p,deadline):
            count+=1
            by_length=defaultdict(list)
            for a,c,path,mask in ears(adj,ring,p):
                by_length[len(path)-1].append((a,c,path,mask))
            for cost,paths in by_length.items():
                for a,c,first,mask in paths:
                    for b,d,second,other in by_length.get(p-cost,()):
                        if not (a<b<c<d) or (b-a)+(d-c)!=p or mask&other:
                            continue
                        routes=[ring[a:b+1],ring[b:c+1],ring[c:d+1],
                                ring[d:]+ring[:a+1],list(first),list(second)]
                        verify(adj,p,routes)
                        return dict(result="witness",p=p,cycles_scanned=count,routes=routes)
    except TimeoutError:
        return dict(result="unknown-time-limit",p=p,cycles_scanned=count)
    return dict(result="exhausted",p=p,cycles_scanned=count)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("graph",type=Path)
    ap.add_argument("--seconds",type=int,default=30)
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    with args.output.open("w") as f:
        for i,line in enumerate(args.graph.read_text().splitlines()):
            adj=graph6(line)
            p=2
            while 3*p-2<=len(adj):
                result=check(adj,p,args.seconds)
                result.update(index=i,order=len(adj))
                f.write(json.dumps(result)+"\n")
                f.flush()
                print(i,p,result["result"],result["cycles_scanned"],flush=True)
                p*=2
