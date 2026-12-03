"""A simple 50-vertex test graph with all cycle lengths checked independently."""
from collections import Counter
from itertools import combinations


def pole(paths):
    G={}
    for path in paths:
        for u,v in zip(path,path[1:]):
            G.setdefault(u,set()).add(v);G.setdefault(v,set()).add(u)
    return G


def walk_to(G,x,y):
    def visit(v,seen):
        if v==y:yield len(seen)-1;return
        for u in G[v]-seen:yield from visit(u,seen|{u})
    return set(visit(x,{x}))


def cycles(G):
    order={v:j for j,v in enumerate(G)};counts=Counter()
    for x in G:
        def visit(path,seen):
            v=path[-1]
            if len(path)>=3 and x in G[v] and order[path[1]]<order[v]:counts[len(path)]+=1
            for u in G[v]-seen:
                if order[x]<order[u]:visit(path+[u],seen|{u})
        visit([x],{x})
    return counts


def construct():
    A=pole([('x','u','y'),('x','v','w','y'),('x','v','a','b','c','y')])
    B=pole([('x',*(f'{j}.{i}' for i in range(1,j)),'y') for j in (3,9,10)])
    assert walk_to(A,'x','y')=={2,3,5} and walk_to(B,'x','y')=={3,9,10}
    assert set(cycles(A))=={5,6,7} and set(cycles(B))=={12,13,19}
    G={}
    for i,F in enumerate((A,B,B)):
        for v,T in F.items():G[i,v]={(i,u) for u in T}
    for i in range(3):
        v=i,'y';u=(i+1)%3,'x';G[v].add(u);G[u].add(v)
    return G


if __name__=='__main__':
    G=construct();stats=cycles(G);degrees=Counter(len(T) for T in G.values())
    assert len(G)==50 and min(degrees)==2
    assert all(L&(L-1) for L in stats)
    print('vertices',len(G),'degree counts',dict(sorted(degrees.items())),'simple cycles',dict(sorted(stats.items())))
