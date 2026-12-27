"""Exact local controls for ordered moving-root coefficients."""
from functools import lru_cache
from collections import Counter
from itertools import combinations
from check_restore_stars import graph, packing, routes, options, power

assert __debug__
stats=Counter()


def subsets(n):
    return [{v for v in range(n) if i>>v&1} for i in range(1<<n)]


def acyclic(g,U):
    seen=set()
    for x in sorted(U):
        if x in seen:continue
        seen.add(x);q=[x]
        for u in q:
            for v in (g[u]&U)-seen:
                seen.add(v);q.append(v)
        if sum(len(g[u]&U) for u in q)!=2*len(q)-2:
            return False
    return True


def choose(g,K,R):
    adjacent=[x for x in R if len(g[x]&R)==1]
    if adjacent:
        a=min(adjacent)
        b,=g[a]&R
        y=(g[a]&K)-{b}
        if acyclic(g,(R-{a,b})|y):return (b,a)
        y,=y
        c=min(g[y]&(R-{a,b}))
        d,=g[c]&R
        stats["peels before creating a cycle"]+=1
        return d,c
    for a,b in combinations(sorted(R),2):
        P=next(routes(g,a,b,K),None)
        if P:return P
    return None


def move(g,K,R,Q):
    assert acyclic(g,R)
    assert all(len(g[x]&K)<=2 for x in R)
    assert len(set(Q))==len(Q) and set(Q)<=K
    assert all(y in g[x] for x,y in zip(Q,Q[1:]))
    b,a=Q[0],Q[-1]
    assert b in R and a in R and b!=a
    assert len(Q)==2 or a not in g[b]
    K2=K-set(Q)
    y=g[a]&K2
    assert len(y)<=1 and not y&R
    R2=(R-set(Q))|y
    assert len(R2)<len(R) and acyclic(g,R2)
    assert all(len(g[x]&K2)<=2 for x in R2)
    stats["safe moves"]+=1
    stats["live slides"]+=len(y)
    return K2,R2


def marks(g,R,initial=None):
    history=[]
    K=set(range(len(g)))
    bound=max(0,len(R)-1)
    while True:
        Q=initial if initial and not history else choose(g,K,R)
        if Q is None:break
        K,R=move(g,K,R,Q)
        history.append(Q)
    assert len(history)<=bound
    assert all(next(routes(g,i,j,K),None) is None for i,j in combinations(R,2))
    return history


def coefficient(ps,fs,Q):
    # Each path appears with one orientation in a family. The flags
    # mark private words, so the extracted coefficient is squarefree.
    y=z=0
    for flags in range(1<<len(Q)):
        marked=[p for i,p in enumerate(Q) if flags>>i&1]
        @lru_cache(None)
        def weight(w,A=False):
            x={0}
            m=len(w)
            for k in (0,1):
                if k:
                    Z=set()
                    for a in x:
                        for b in range(a,m+1):
                            if (A and (a==b or power(b-a))) or (not A and power(b-a+1)):
                                Z.symmetric_difference_update({b})
                    x=Z
                for p in (marked[::-1] if k else marked):
                    if A ^ bool(k):
                        p=p[::-1]
                    Z=x.copy()
                    for a in x:
                        if w[a:a+len(p)]==p:
                            Z.symmetric_difference_update({a+len(p)})
                    x=Z
            return int(m in x)
        a=sum(all(weight(p) for p in P) for P in ps)%2
        y^=a
        if fs is not None:
            b=sum(all(weight(p,True) for p in P) for P in fs)%2
            assert b==a
            z^=b
            stats["forest evaluations"]+=1
        stats["path evaluations"]+=1
    assert y==1
    if fs is not None:
        assert z==1
        total=0
        for D in fs:
            pieces=D.copy()
            for p in Q:
                k=len(p)
                for i,w in enumerate(pieces):
                    if w[:k]==p[::-1]:
                        pieces[i]=w[k:]
                        break
                    if w[-k:]==p:
                        pieces[i]=w[:-k]
                        break
                else:break
            else:
                total+=all(not w or power(len(w)) for w in pieces)
        assert total%2
        stats["retained marked forests"]+=total


def exhaustive():
    for n in range(1,6):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            g=graph(n,[e for i,e in enumerate(pairs) if mask>>i&1])
            if max(map(len,g))>3:continue
            for R in subsets(n):
                if any(len(g[i])>2 for i in R) or not acyclic(g,R):continue
                Q=marks(g,R)
                coefficient(packing(g,R),None,Q)
                stats["root instances"]+=1


def residual(n,chords):
    E=[(i,(i+1)%n) for i in range(n)]+list(chords)
    g=graph(n,E);K=set(range(n))
    for a,b in E:
        for path in routes(g,a,b,K):
            assert len(path)==2 or not power(len(path))
    R={v for v in K if len(g[v])==2}
    ps=packing(g,R)
    fs=[D for D,_,_ in options(n,E,R)]
    Q=marks(g,R)
    coefficient(ps,fs,Q)
    print("n,roots,steps,eligible forests",n,len(R),list(map(len,Q)),len(fs))
    if all(not g[v]&R for v in R):
        for a,b in combinations(sorted(R),2):
            for p in routes(g,a,b,K):
                Q=marks(g,R,p)
                coefficient(ps,fs,Q)
                stats["forced first paths"]+=1


def main():
    exhaustive()
    residual(10,[(0,4),(2,7)])
    residual(10,[(0,2),(1,6),(3,7)])
    residual(12,[(0,4),(1,7),(2,10)])
    for mask in (380208,439472):
        pairs=list(combinations(range(7),2))
        E=[e for i,e in enumerate(pairs) if mask>>i&1]
        g=graph(7,E);K=set(range(7))
        R={v for v in K if len(g[v])==2}
        assert all(not g[v]&R for v in R)
        ps=packing(g,R)
        fs=[D for D,_,_ in options(7,E,R)]
        for a,b in combinations(sorted(R),2):
            for p in routes(g,a,b,K):
                coefficient(ps,fs,marks(g,R,p))
                stats["forced first paths"]+=1
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
