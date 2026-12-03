"""Directly test geodesic contact counts in edge-deleted cubic graphs."""
from collections import Counter,deque
from itertools import combinations
from pathlib import Path
import argparse
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'physical_dichotomy'))
from blocks import cycles_paths,graph6


def distances(adj,start):
    dist={start:0};todo=deque([start])
    while todo:
        v=todo.popleft()
        for w in adj[v]:
            if w not in dist:
                dist[w]=dist[v]+1;todo.append(w)
    return dist


def check(line,counts,examples):
    n,edges=graph6(line)
    adj=[set() for _ in range(n)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    squares=set()
    for i,j in combinations(range(n),2):
        for a,b in combinations(adj[i]&adj[j],2):
            squares.add(frozenset(tuple(sorted(e)) for e in [(i,a),(a,j),(j,b),(b,i)]))
    useful={e for e in edges if all(e in c for c in squares)}
    if not useful:return
    cycles=list(cycles_paths(n,edges))
    for k,(s,t) in enumerate(edges):
        if (s,t) not in useful:continue
        # K itself need not avoid longer powers. Only check the generic C4-free
        # geometry, and only the generic contact-count bounds that need no minimality.
        lens=sorted({c.bit_count()-1 for c in cycles if c>>k&1})
        if len(lens)<2:continue
        d=lens[0];g=lens[1]-d
        if g<3:continue
        adj[s].remove(t);adj[t].remove(s)
        ds=distances(adj,s);dt=distances(adj,t)
        D={i for i in ds if i in dt and ds[i]+dt[i]==d}
        U={v for v in D-{s,t} if len(adj[v]&D)==2}
        assert not any(ds[w]==ds[v] for v in D for w in adj[v]&D)
        assert 3*len(U)>=2*d-4
        if g>=5:assert len(U)>=d-3
        r=(g-3)//2; neighborhoods=[]
        for v in U:
            z,=adj[v]-D;dist=distances({i:a-D for i,a in enumerate(adj)},z)
            near={i for i,x in dist.items() if x<=r}
            assert not any(near&C for C in neighborhoods)
            neighborhoods.append(near)
        adj[s].add(t);adj[t].add(s)
        counts[g]+=1
        if g not in examples:examples[g]=(n,line,(s,t),d,len(U),len(D),lens)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('orders',nargs='+',type=int);args=p.parse_args();examples={}
    for n in args.orders:
        counts=Counter()
        for line in (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines():check(line,counts,examples)
        print(n,dict(sorted(counts.items())),flush=True)
    print(examples)
