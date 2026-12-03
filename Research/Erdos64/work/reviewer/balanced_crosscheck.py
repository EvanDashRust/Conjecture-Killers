"""Independent K4 check using symmetric differences of the three equal cycles."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

from two_defects import graph6


def edge(u,v):
    return tuple(sorted((u,v)))


def cycles(adj, size):
    result=set()
    def visit(path,used):
        if len(path)==size:
            if path[0] in adj[path[-1]]:
                result.add(frozenset(edge(u,v) for u,v in zip(path,path[1:]+path[:1])))
            return
        for v in adj[path[-1]]-used:
            if v>path[0]:visit(path+[v],used|{v})
    for u in range(len(adj)):visit([u],{u})
    return result


def vertex_connected(adj, removed):
    nodes=set(range(len(adj)))-removed
    reached={next(iter(nodes))}
    while True:
        new=set().union(*(adj[v] for v in reached)) & nodes
        if new<=reached:return reached==nodes
        reached|=new


def kernel_is_k4(union):
    adj={u:set() for e in union for u in e}
    for a,b in union:adj[a].add(b);adj[b].add(a)
    roots={u for u in adj if len(adj[u])==3}
    if len(roots)!=4:return False
    routes=set()
    for a in roots:
        for b in adj[a]:
            prev,cur=a,b
            while cur not in roots:
                assert len(adj[cur])==2
                prev,cur=cur,next(iter(adj[cur]-{prev}))
            routes.add(edge(a,cur))
    return routes=={edge(a,b) for a,b in combinations(roots,2)}


def run(file):
    g=graph6(Path(file).read_bytes().strip())
    adj=[{v for v in range(len(g)) if mask>>v&1} for mask in g]
    assert all(len(a)==3 for a in adj)
    ok={k:sum(vertex_connected(adj,set(removed)) for removed in combinations(range(len(g)),k)) for k in (0,1,2)}
    print('connectivity passes',ok)
    p=2
    while 3*p-2<=len(g):
        rings=cycles(adj,2*p)
        candidates=models=0
        for c1,c2 in combinations(rings,2):
            if c1^c2 in rings:
                candidates+=1
                models+=kernel_is_k4(c1|c2)
        assert candidates%3==0 and models%3==0
        print('p',p,'cycles',len(rings),'zero-sum triples',candidates//3,'balanced K4 witnesses',models//3)
        p*=2


if __name__=='__main__':
    for src in sys.argv[1:]:run(src)
