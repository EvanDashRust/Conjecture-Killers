"""Simple core search on published C4,C8-free cubic graphs at orders 24,26."""
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen
from bridge_tests import cadical,here
from parity_search import graph6,bits,check_graph
from simple_core import solve

def vertex_cut(adj):
    n=len(adj)
    for k in range(3):
        for removed in combinations(range(n),k):
            vertices=((1<<n)-1)^sum(1<<v for v in removed)
            seen=vertices&-vertices
            front=seen
            while front:
                new=0
                for v in bits(front):
                    new|=adj[v]
                front=new&vertices&~seen
                seen|=front
            if seen!=vertices:
                return removed
    return None

if __name__=="__main__":
    out=here/"published_simple"
    out.mkdir(exist_ok=True)
    for n in (24,26):
        file=f"order{n}_markstrom.g6"
        path=out/file
        if not path.exists():
            source="https://raw.githubusercontent.com/oaustegard/experiments/main/erdos-gyarfas/data/"
            path.write_bytes(urlopen(source+file,timeout=20).read())
        for i,line in enumerate(path.read_text().splitlines()):
            adj=graph6(line)
            check_graph(adj)
            assert len(adj)==n
            results=[]
            for t in (2,4):
                result=solve(adj,t,cadical,out/f"g{n}_{i}_t{t}",25)
                results.append(result["result"])
            print(n,i,vertex_cut(adj),*results,flush=True)
