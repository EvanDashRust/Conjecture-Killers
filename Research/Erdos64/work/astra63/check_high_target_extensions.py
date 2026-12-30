"""Controls for high_target_extensions. Run python -B check_high_target_extensions.py."""

from itertools import combinations
from collections import Counter


def components(V,N):
    available=set(V)
    while available:
        x=available.pop()
        reached={x}
        stack=[x]
        while stack:
            v=stack.pop()
            for w in N[v]&available:
                available.remove(w)
                stack.append(w)
                reached.add(w)
        yield reached


def greedy_path(x,t,T,N):
    if not t:return [x]
    for w in sorted(N[x]-T):
        suffix=greedy_path(w,t-1,T|{w},N)
        if suffix:return [x]+suffix
    return []


def dfs(u,K,N):
    out={}
    def explore(v,level):
        out[v]=level
        for w in sorted(N[v]&K):
            if w not in out:explore(w,level+1)
    explore(u,1)
    return out


def run(N,A,X,paths,t):
    done=[p[:t+1] for p in paths if len(p)>t]
    short=[p for p in paths if len(p)<=t]
    B=A|X|set().union(*(set(p) for p in done+short))
    S=set(B)
    waiting=set()
    for p in short:
        q=greedy_path(p[-1],t,S,N)
        if q:
            done.append(p+q[1:])
            S.update(q)
        else:
            waiting.add(p[-1])
    assert len(done)+len(waiting)==len(paths)
    assert sum(map(len,done))==len(set().union(*(set(p) for p in done)))
    assert all(len(p)>=t+1 and set(p)&A=={p[0]} for p in done)
    levels={}
    for K in components(set(range(len(N)))-S,N):
        touched=set().union(*(N[z]&K for z in waiting))
        if touched:
            levels.update(dfs(min(touched),K,N))
    assert max(levels.values(),default=0)<=t
    W=set(S)
    for j in range(1,t+1):
        roots={v for v,d in levels.items() if d==j}
        assert len(roots)<=2*len(W)
        W.update(roots)
    assert len(W)<=3**t*len(S)
    assert all(N[z]<=W for z in waiting)
    assert sum(len(N[z]) for z in waiting)<=4*len(W)
    return bool(waiting),bool(levels)


def checks(n):
    edges=list(combinations(range(n),2))
    V=set(range(n))
    counts=Counter()
    for m in range(1<<len(edges)):
        N=[set() for _ in range(n)]
        for j,(x,y) in enumerate(edges):
            if m>>j&1:
                N[x].add(y)
                N[y].add(x)
        rest=set(V)
        while rest:
            v=min(rest,key=lambda w:len(N[w]&rest))
            if len(N[v]&rest)>2:break
            rest.remove(v)
        if rest:continue
        X={x for x in V if len(N[x])<3}
        for x,y in combinations(V-X,2):
            A={x,y}
            for t in range(1,4):
                waiting,layers=run(N,A,X,[[x],[y]],t)
                counts["pairs"]+=1
                counts["unserved"]+=int(waiting)
                counts["depths"]+=int(layers)
    print("labelled",n,sorted(counts.items()))


def trees():
    # Many genuine roots, with a private binary fan of prescribed depth.
    tests=0
    for branches in range(1,9):
        for height in range(1,7):
            N=[set() for _ in range(2+2*branches)]
            def link(x,y):
                N[x].add(y)
                N[y].add(x)
            paths=[]
            for i in range(branches):
                x=2+2*i
                link(x,x+1)
                paths.append([x,x+1])
                front=[x+1]
                for j in range(height):
                    nxt=[]
                    for w in front:
                        for _ in range(2):
                            nxt.append(len(N))
                            N.append(set())
                            link(w,nxt[-1])
                    front=nxt
            # Use distinct low leaves as the initial exceptions.
            X={j for j,ns in enumerate(N) if len(ns)<3}
            for t in range(1,height+2):
                run(N,{p[0] for p in paths},X,paths,t)
                tests+=1
    print("nontrivial accesses",tests)


if __name__=='__main__':
    for n in range(4,7):
        checks(n)
    trees()
