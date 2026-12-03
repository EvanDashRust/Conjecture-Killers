"""Construct and check a cubic two-pole with all Hamiltonian-spine chords at one gap."""

from collections import deque
import argparse
import json
from pathlib import Path


def close_sites(adj, start, radius):
    reached = {start}
    frontier = {start}
    for _ in range(radius):
        frontier = {v for u in frontier for v in adj[u]} - reached
        if not frontier:
            break
        reached.update(frontier)
    return reached


def construct(n, g):
    graph = [{v for v in (u - 1, u + 1) if 0 <= v < 2*n} for u in range(2*n)]
    matching = {}
    free_left, free_right = set(range(n)), set(range(n, 2*n))
    switches = 0
    def join(u, v):
        assert v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)
        matching[u] = v
    while free_left:
        u = min(free_left)
        near_u = close_sites(graph, u, g)
        far = free_right - near_u
        if far:
            v = min(far)
            join(u, v)
        else:
            v = min(free_right)
            forbidden = near_u | close_sites(graph, v, g)
            options = [(x,y) for x,y in sorted(matching.items()) if x not in forbidden and y not in forbidden]
            if not options:
                raise ValueError("no sufficiently distant edge at this sample order")
            x,y = options[0]
            graph[x].remove(y)
            graph[y].remove(x)
            join(u, y)
            join(x, v)
            switches += 1
        free_left.remove(u)
        free_right.remove(v)
    return [matching[i] for i in range(n)], switches


def audit(mates):
    n = len(mates)
    assert sorted(mates) == list(range(n, 2*n))
    edges = [(u,u+1) for u in range(2*n-1)] + list(enumerate(mates))
    assert len(edges) == len(set(edges))
    adj = [set() for _ in range(2*n)]
    for u,v in edges:
        assert u != v
        adj[u].add(v)
        adj[v].add(u)
    assert list(map(len,adj)) == [2]+[3]*(2*n-2)+[2]
    # Independently measure the shortest alternate path for each chord.
    # Every cycle contains at least one chord, since the surviving spine is a path.
    girth = 2*n + 1
    for u,v in enumerate(mates):
        todo = deque([(u,0)])
        seen = {u}
        while todo:
            a,d = todo.popleft()
            if a == v:
                girth = min(girth, d+1)
                break
            for w in adj[a] - seen:
                if a == u and w == v:
                    continue
                seen.add(w)
                todo.append((w,d+1))
    return girth


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--half",type=int,default=512)
    ap.add_argument("--girth",type=int,default=9)
    ap.add_argument("--check",type=Path)
    args=ap.parse_args()
    if args.check:
        saved=json.loads(args.check.read_text(encoding="utf8"))
        args.half, args.girth = saved["half"], saved["requested_girth"]
    mates,switches=construct(args.half,args.girth)
    actual_girth=audit(mates)
    assert actual_girth >= args.girth
    record=dict(half=args.half,requested_girth=args.girth,actual_girth=actual_girth,
                switches=switches,mates=mates)
    if args.check:
        assert record==saved
        print(f"Verified {2*args.half} vertices, girth {actual_girth}, central chord gap.")
    else:
        print(json.dumps(record,indent=2))
