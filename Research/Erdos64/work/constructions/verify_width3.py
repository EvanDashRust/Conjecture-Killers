"""Independent direct search through all first eleven positions of a width-3
vertex ordering. No quotient by graph isomorphism or recorded path-state.
Any forgotten vertex must already have degree at least three."""
from collections import Counter
from itertools import combinations
from time import perf_counter

count=Counter();dead=Counter()
def cycle_by_new_vertex(graph):
    v=len(graph)-1
    def walk(u,path):
        if len(path) in (4,8) and v in graph[u]:return True
        if len(path)==8:return False
        return any(w not in path and walk(w,path+(w,)) for w in graph[u])
    return walk(v,(v,))

def visit(graph,active):
    n=len(graph)
    count[n]+=1
    assert n<11,('11-vertex prefix',graph,active)
    assert not n or active, ('finished graph',graph)
    for k in range(len(active)+1):
        for chosen in combinations(active,k):
            extended=graph+[set(chosen)]
            for v in chosen:extended[v].add(n)
            if not cycle_by_new_vertex(extended):
                eligible=tuple(active)+(n,)
                mandatory=tuple(v for v in eligible if len(extended[v])<3)
                free=sorted(set(eligible)-set(mandatory))
                for extra in range(4-len(mandatory)):
                    for kept in combinations(free,extra):
                        visit(extended,mandatory+kept)
            for v in chosen:extended[v].remove(n)

if __name__=='__main__':
    start=perf_counter();visit([],())
    print('literal prefixes by order',sorted(count.items()),'time',round(perf_counter()-start,3))
