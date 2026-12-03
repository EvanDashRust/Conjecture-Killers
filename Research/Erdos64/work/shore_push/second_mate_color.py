"""Test marked-chart obstructions with the exact six-port degree and parity data."""
import argparse
from collections import Counter
from itertools import combinations
import json
from second_mate_charts import BASE, allowed_roots, covered, sites, unpack


def coloring(g,mono):
    colors={0:0}
    stack=[0]
    while stack:
        u=stack.pop()
        for v in sites(g[u]):
            z=colors[u] ^ int(tuple(sorted((u,v))) not in mono)
            if v in colors:
                if colors[v]!=z:
                    return None
            else:
                colors[v]=z
                stack.append(v)
    return colors


def build(g,e,f,marks):
    graph=[set(sites(row)) for row in g]
    for u,v in (e,f):
        graph[u].remove(v)
        graph[v].remove(u)
    if marks[0]==marks[1]:
        a,b=marks[0]
        graph[a].remove(b)
        graph[b].remove(a)
        x,y=len(g),len(g)+1
        graph.extend(({a,y},{x,b}))
        graph[a].add(x)
        graph[b].add(y)
    else:
        for a,b in marks:
            graph[a].remove(b)
            graph[b].remove(a)
            x=len(graph)
            graph.append({a,b})
            graph[a].add(x)
            graph[b].add(x)
    return graph


def suppressed(g):
    old=[i for i,row in enumerate(g) if len(row)==3]
    h={u:set() for u in old}
    for u in old:
        for v in g[u]:
            prev=u
            while v not in h:
                nxt,=g[v]-{prev}
                prev,v=v,nxt
            if v==u or v in h[u]:
                return False
            h[u].add(v)
    if not old:
        return False
    for a,b in combinations(old,2):
        seen={a,b}
        start=next(v for v in old if v not in seen)
        seen.add(start)
        todo=[start]
        while todo:
            for v in h[todo.pop()]-seen:
                seen.add(v)
                todo.append(v)
        if len(seen)!=len(old):
            return False
    return len(old)>=4


def circuit(g,k):
    def visit(s,u,path):
        if len(path)==k:
            return path if s in g[u] else None
        for v in sorted(g[u]):
            if v>s and v not in path:
                r=visit(s,v,path+[v])
                if r:return r
    for s in range(len(g)-k+1):
        result=visit(s,s,[s])
        if result:return result


def run(n):
    counts=Counter()
    examples={}
    for token in (BASE/f"cub{n:02}.g6").read_bytes().splitlines():
        g=unpack(token)
        edges,roots=allowed_roots(g)
        for e in sorted(roots):
            access=covered(g,edges,e)
            if access is None:continue
            for j,f in enumerate(edges):
                if f not in roots or set(e)&set(f) or any(v&(1<<j) for v in access.values()):
                    continue
                rest=[a for a in edges if a not in (e,f)]
                for marks in [*combinations(rest,2),*((a,a) for a in rest)]:
                    double=marks[0]==marks[1]
                    mono={e,f} if double else {e,f,*marks}
                    color=coloring(g,mono)
                    if color is None or color[e[0]]==color[f[0]]:continue
                    if not double and color[marks[0][0]]==color[marks[1][0]]:continue
                    counts["signed"]+=1
                    phys=build(g,e,f,marks)
                    if not suppressed(phys):continue
                    counts["crossing_core"]+=1
                    ex=dict(g6=token.decode(),root=e,other=f,subdivisions=marks)
                    examples.setdefault("crossing_core",ex)
                    reverse=covered(g,edges,f)
                    if reverse is None:
                        counts["reverse_on_triangle"]+=1
                    elif not any(mask&(1<<edges.index(e)) for mask in reverse.values()):
                        counts["both_directions_fail"]+=1
                        examples.setdefault("both_directions_fail",ex)
                    if any(circuit(phys,1<<i) for i in range(2,len(phys).bit_length())):
                        continue
                    counts["crossing_hard"]+=1
                    opp=[set(r) for r in phys]
                    for u,v in (e,f):
                        opp[u].add(v)
                        opp[v].add(u)
                    cyc=next((p for i in range(2,len(opp).bit_length())
                              if (p:=circuit(opp,1<<i))),None)
                    examples.setdefault("crossing_hard",dict(**ex,physical_cycle=cyc))
    print(json.dumps(dict(n=n,counts=dict(counts),examples=examples)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("orders",nargs="+",type=int)
    for size in p.parse_args().orders:run(size)
