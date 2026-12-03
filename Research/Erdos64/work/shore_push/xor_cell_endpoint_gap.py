"""Finite integer checks for the XOR rectangle obstruction and a physical cell."""

import argparse
from collections import deque
import json
from pathlib import Path


def gap_check(m,k):
    n=4**m
    mask=sum(1<<(2*j+1) for j in range(m))
    distances=set()
    pairs=0
    for a in range(n):
        pa=a^mask
        for b in range(a+1,n):
            distances.add(b-a+abs((b^mask)-pa))
            pairs+=1
    for z in distances:
        baseline=k*z
        lo=1<<(baseline.bit_length()-1)
        hi=2*lo
        assert 49*(baseline-lo)>=baseline
        assert 96*(hi-baseline)>=5*hi
        if z>=200:
            # Worst arbitrary endpoint error is at most 2k, with both rungs counted.
            assert baseline+2*k<hi
            assert baseline-2*k-lo>z//2+1
    return dict(level=m,cells=n,pairs=pairs,distance_values=len(distances),
                max_distance=max(distances),large_distance_values=sum(z>=200 for z in distances))


def ball(graph,u,radius):
    seen={u}
    front={u}
    for _ in range(radius):
        front={w for v in front for w in graph[v]}-seen
        if not front:
            break
        seen.update(front)
    return seen


def distance(graph,u,v,missing=None):
    pending=deque([(u,0)])
    seen={u}
    while pending:
        a,d=pending.popleft()
        if a==v:
            return d
        for b in graph[a]-seen:
            if missing is not None and (a,b) in (missing,missing[::-1]):
                continue
            seen.add(b)
            pending.append((b,d+1))
    raise ValueError("unreachable pair")


def construct(k,g):
    hub=2*k
    graph=[set() for _ in range(hub+1)]
    def edge(u,v):
        assert u!=v and v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)
    for i in range(k-1):
        edge(i,i+1)
        edge(k+i,k+i+1)
    corners=(0,k-1,k,2*k-1)
    for v in corners:
        edge(v,hub)
    assert k+1>=g
    left,right=set(range(k)),set(range(k,2*k))
    match={}
    swaps=0
    def match_edge(u,v):
        edge(u,v)
        match[u]=v
    while left:
        u=min(left)
        close=ball(graph,u,g)
        far=right-close
        if far:
            v=min(far)
            match_edge(u,v)
        else:
            v=min(right)
            bad=close|ball(graph,v,g)
            candidates=[(x,y) for x,y in sorted(match.items()) if x not in bad and y not in bad]
            if not candidates:
                raise ValueError("finite trial needs more sites or different choices")
            x,y=candidates[0]
            graph[x].remove(y)
            graph[y].remove(x)
            match_edge(u,y)
            match_edge(x,v)
            swaps+=1
        left.remove(u)
        right.remove(v)
    graph.pop()
    for v in corners:
        graph[v].remove(hub)
    girth=min(distance(graph,u,v,(u,v))+1 for u,v in match.items())
    separation=min(distance(graph,u,v) for j,u in enumerate(corners) for v in corners[j+1:])
    assert girth>=g and separation>=g-2
    assert all(len(row)==(2 if v in corners else 3) for v,row in enumerate(graph))
    return dict(k=k,requested_augmented_girth=g,actual_cell_girth=girth,
                minimum_corner_distance=separation,switches=swaps,
                bottom_offsets=[match[i]-k for i in range(k)])


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cell",type=int,default=224)
    ap.add_argument("--girth",type=int,default=7)
    ap.add_argument("--check",type=Path)
    args=ap.parse_args()
    if args.check:
        expected=json.loads(args.check.read_text(encoding="utf8"))
        args.cell=expected["cell"]["k"]
        args.girth=expected["cell"]["requested_augmented_girth"]
    assert args.cell%7==0 and (args.cell//7)&(args.cell//7-1)==0 and args.cell>=56
    result=dict(cell=construct(args.cell,args.girth),
                levels=[gap_check(m,args.cell) for m in range(1,6)])
    if args.check:
        assert result==expected
        print("Verified physical cell degrees, girth, corner distances, and all endpoint "
              "pairs at levels 1 through 5.")
    else:
        print(json.dumps(result,indent=2))
