"""Finite subcubic physical control for unbounded primitive through menus.

The verifier suppresses only private subdivisions of individual skeleton edges.
It enumerates all weighted skeleton circuits, including parallel two-edge
circuits, independently of the ladder formula. Output paths in the JSON witness
are ordered lists of actual unit edges.
"""
import json
from itertools import combinations
from math import gcd
from pathlib import Path


def make(n=4):
    paths = []
    fresh = 2*(n+1)
    def point():
        nonlocal fresh
        result = fresh
        fresh += 1
        return result
    def chain(u, v, length):
        paths.append([u] + [point() for _ in range(length-1)] + [v])
    for i in range(n+1):
        chain(2*i, 2*i+1, 20)
    for i in range(n):
        u, v = 2*i, 2*i+2
        a,b,c,d = [point() for _ in range(4)]
        chain(u,a,1)
        chain(a,b,20)
        chain(a,b,20+126)
        chain(b,c,1)
        chain(c,d,20)
        chain(c,d,20+40)
        chain(d,v,1)
        chain(u+1,v+1,126-43)
    return paths


def verify(paths):
    edges=set()
    adj={}
    internal=set()
    ends={x for path in paths for x in (path[0],path[-1])}
    for path in paths:
        assert len(set(path))==len(path)
        middle=set(path[1:-1])
        assert middle.isdisjoint(ends|internal)
        internal.update(middle)
        for a,b in zip(path,path[1:]):
            edge=tuple(sorted((a,b)))
            assert edge not in edges
            edges.add(edge)
            adj.setdefault(a,set()).add(b)
            adj.setdefault(b,set()).add(a)
    assert min(map(len,adj.values()))==2 and max(map(len,adj.values()))==3
    reachable=set()
    todo=[next(iter(adj))]
    while todo:
        u=todo.pop()
        if u not in reachable:
            reachable.add(u)
            todo.extend(adj[u]-reachable)
    assert reachable==set(adj)
    # Literal circuit search on the subdivision skeleton, with parallel routes
    # separately indexed. Rotations/reflections are deduplicated by edge set.
    arcs={u:[] for u in ends}
    for j,path in enumerate(paths):
        a,b=path[0],path[-1]
        arcs[a].append((j,b)); arcs[b].append((j,a))
    circuits=set()
    for start in sorted(ends):
        def visit(u,vertices,used):
            for j,v in arcs[u]:
                if j in used: continue
                if v==start and used:
                    circuits.add(frozenset(used|{j}))
                elif v>start and v not in vertices:
                    visit(v,vertices|{v},used|{j})
        visit(start,{start},set())
    lengths={sum(len(paths[j])-1 for j in cycle) for cycle in circuits}
    assert all(k & (k-1) for k in lengths)
    qs={63,20}
    assert gcd(*qs)==1
    residues={11*k%63 for k in lengths}
    dyadic_res={11*pow(2,i,63)%63 for i in range(2,8)}
    assert residues.isdisjoint(dyadic_res)
    print("vertices",len(adj),"edges",len(edges),"degree-two",sum(len(a)==2 for a in adj.values()))
    print("all physical circuits",len(circuits),"distinct lengths",len(lengths),
          "range",min(lengths),max(lengths))
    print("11*length mod 63",sorted(residues),"dyadic residues",sorted(dyadic_res))
    print("each cell has charged excesses 0,40,126,166; gcd 2; bounded baseline 126")


if __name__=="__main__":
    dest=Path(__file__).with_name("irrational_rail_control.json")
    paths=make()
    if not dest.exists():
        dest.write_text(json.dumps({"unit_paths":paths},separators=(",",":"))+"\n",encoding="ascii")
    saved=json.loads(dest.read_text())["unit_paths"]
    assert paths==saved
    verify(saved)
