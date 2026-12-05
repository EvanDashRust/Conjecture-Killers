"""Audit each reached width-three profile using actual vertex/edge lists and simple DFS."""
from itertools import combinations,permutations

from three_socket_slices import LINK,PAIRS,TILES,rules

BOUND=16
MASK=(1<<(BOUND+1))-1
POWER=(1<<4)|(1<<8)|(1<<16)


def attach(graph,tips,order,name):
    g=[set(ns) for ns in graph]+[set(),set()]
    xx,yy=len(g)-2,len(g)-1
    a,b,c=(tips[i] for i in order)
    def edge(u,v):
        if u is None:
            return
        assert u!=v and v not in g[u]
        g[u].add(v)
        g[v].add(u)
    if name=='rung':
        edge(a,xx); edge(b,yy); edge(xx,yy)
        nt=(xx,yy,c)
    elif name=='neck':
        if a is not None and a==b:
            return
        edge(a,xx); edge(b,xx); edge(xx,yy)
        nt=(yy,yy,c)
    else:
        if b is not None and b==c:
            return
        edge(a,xx); edge(b,yy); edge(c,yy)
        nt=(xx,xx,yy)
    return g,nt


def paths(g,x,y):
    if x is None or y is None:
        return 0
    mask=0
    def dfs(v,seen):
        nonlocal mask
        if v==y:
            mask|=1<<len(seen)
        elif len(seen)<BOUND:
            for w in g[v]-seen:
                dfs(w,seen|{w})
    dfs(x,{x})
    return mask


def new_dyadic(g):
    for v in (len(g)-2,len(g)-1):
        for x,y in combinations(g[v],2):
            def dfs(u,seen):
                if u==y:
                    return len(seen) in (4,8,16)
                if len(seen)>=BOUND:
                    return False
                return any(dfs(w,seen|{w}) for w in g[u]-seen)
            if dfs(x,{v,x}):
                return True
    return False


def run():
    states={(0,0,0):([],(None,None,None))}
    pref={name:rules(ed) for name,ed in TILES.items()}
    tested=0
    for depth in range(1,16):
        nxt={}
        for g,tips in states.values():
            for order in permutations(range(3)):
                ot=tuple(tips[j] for j in order)
                base=tuple(paths(g,ot[i],ot[j]) for i,j in PAIRS)+(1,)
                for name in TILES:
                    result=attach(g,tips,order,name)
                    if result is None:
                        continue
                    tested+=1
                    graph,nt=result
                    projected=[0]*len(LINK)
                    for o,k,n in pref[name]:
                        projected[o]|=(base[k]<<n)&MASK
                    dead=new_dyadic(graph)
                    assert dead==bool(projected[-1]&POWER),(depth,tips,order,name)
                    if not dead:
                        real=tuple(paths(graph,nt[i],nt[j]) for i,j in PAIRS)
                        assert real==tuple(projected[:3]),(depth,tips,order,name,real,projected)
                        nxt.setdefault(tuple(sorted(real)),(graph,nt))
        print(depth,len(nxt),tested,flush=True)
        states=nxt
    assert not states
    print('All comparisons passed. Entries count physical vertices, so a closed simple cycle has the same number of edges.')


if __name__=='__main__':
    run()
