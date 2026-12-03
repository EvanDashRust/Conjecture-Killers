"""Exact terminal spectra of the odd-intersection prism with physical lengths 1,2,3."""
from itertools import combinations
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
BASE=[(0,1),(0,2),(1,2),(0,3),(1,4),(3,4),(2,5),(3,5),(4,5)]


def build():
    graph=[[] for _ in range(6)]
    ports=[]
    for u,v in BASE:
        length=1 if (u,v)==(0,1) else (3 if (u,v)==(2,5) else 2)
        for _ in range(length-1):
            w=len(graph)
            graph.append([u])
            graph[u].append(w)
            ports.append(w)
            u=w
        graph[u].append(v)
        graph[v].append(u)
    return graph,ports


def paths(graph,u,v):
    def visit(path):
        if path[-1]==v:
            yield len(path)-1
            return
        for w in graph[path[-1]]:
            if w not in path:
                yield from visit(path+[w])
    return sorted(set(visit([u])))


def main():
    graph,ports=build()
    ps={pair:paths(graph,*pair) for pair in combinations(ports,2)}
    menus=sorted({tuple(s) for s in ps.values()})
    print('common',sorted(set.intersection(*(set(s) for s in ps.values()))))
    for menu in menus:
        print(menu, sum(tuple(s)==menu for s in ps.values()))
    bad=[]
    for a,b in combinations(list(ps)+[None],2):
        if b is None:
            b=a
        if not any((x+y+2)&(x+y+1)==0 for x in ps[a] for y in ps[b]):
            bad.append((a,b))
    print('incompatible pairs',len(bad))
    (HERE/'prism_ports.json').write_text(json.dumps(dict(
        adjacency=graph,ports=ports,menus={str(k):v for k,v in ps.items()},
        incompatible=bad),indent=1)+'\n')


if __name__=='__main__':
    main()
