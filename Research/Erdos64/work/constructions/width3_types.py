from itertools import combinations,permutations,product
from collections import defaultdict,Counter
from verify_width3 import cycle_by_new_vertex

def canonical(graph,active):
    n=len(graph)
    color=tuple((int(i in active),len(row)) for i,row in enumerate(graph))
    while True:
        values=sorted(set(color))
        cid=[values.index(c) for c in color]
        new=tuple((cid[i],tuple(sorted(cid[j] for j in row))) for i,row in enumerate(graph))
        if len(set(new))==len(values):break
        color=new
    cells=[[i for i in range(n) if cid[i]==j] for j in range(len(values))]
    best=None
    for lists in product(*(permutations(c) for c in cells)):
        p=tuple(v for cell in lists for v in cell)
        act=tuple(p.index(v) for v in active)
        code=(tuple(sorted(act)),tuple(sum(1<<p.index(v) for v in graph[u])for u in p))
        if best is None or code<best:best=code
    return best if best is not None else ((),())

def expand(graph,active):
    n=len(graph)
    for k in range(len(active)+1):
        for chosen in combinations(active,k):
            g=[set(row) for row in graph]+[set(chosen)]
            for v in chosen:g[v].add(n)
            if cycle_by_new_vertex(g):continue
            eligible=tuple(active)+(n,)
            mandatory=tuple(v for v in eligible if len(g[v])<3)
            free=sorted(set(eligible)-set(mandatory))
            for m in range(4-len(mandatory)):
                for extra in combinations(free,m):
                    yield g,mandatory+extra,chosen

if __name__=='__main__':
    models={((),()):([],())}
    for d in range(1,12):
        nxt={}
        for code,(g,act) in models.items():
            for gg,s,c in expand(g,act):
                key=canonical(gg,s);nxt[key]=gg,s
        print(d,len(nxt))
        if d>=4:
            for g,s in nxt.values():
                print(' active',s,'edges',[(u,v)for u,row in enumerate(g) for v in row if u<v])
        models=nxt
