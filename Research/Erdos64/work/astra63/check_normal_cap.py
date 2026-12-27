"""Small structural controls. Graphs used to test cut charges need not
themselves avoid dyadics. The moving-root tests use dyadic-free remainders.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
from check_restore_stars import graph, packing, options
from check_moving_roots import marks,coefficient

assert __debug__
rng=Random(125519)
counts=Counter()


def partitionable(n,E):
    # Local pairings with the required ends. For each test below
    # this is used on a small leaf cap or a small host only.
    A=[[] for _ in range(n)]
    for j,(x,y) in enumerate(E):
        A[x].append(j);A[y].append(j)

    def pairs(t):
        if not t:
            yield []
        elif len(t)%2:
            for i in range(len(t)):
                yield from pairs(t[:i]+t[i+1:])
        else:
            for j in range(1,len(t)):
                for q in pairs(t[1:j]+t[j+1:]):
                    yield q+[(t[0],t[j])]

    for config in product(*(list(pairs(v)) for v in A)):
        sets=[set(e) for e in E]
        owner=list(range(len(E)))
        ok=True
        for v,P in enumerate(config):
            for a,b in P:
                i,j=owner[a],owner[b]
                if i==j or sets[i]&sets[j]!={v}:
                    ok=False
                    break
                sets[i] |= sets[j]
                owner=[i if p==j else p for p in owner]
            if not ok:
                break
        if ok:
            return True
    return False


def reach(g,S,x):
    seen={x};q=[x]
    for v in q:
        for u in (g[v]&S)-seen:
            q.append(u);seen.add(u)
    return seen


def cap(g,U):
    name={u:i for i,u in enumerate(sorted(U))}
    n=len(U);E=[]
    for u in U:
        for v in g[u]:
            if v in U:
                if u<v:E.append((name[u],name[v]))
            else:
                E.append((name[u],n));n+=1
    return n,E


def costs(n,E,verify=False,priced=False):
    G=graph(n,E)
    Y={x for x in range(n) if len(G[x])!=3}
    assert all(len(x)>=2 for x in G)
    assert all(not G[x]&Y for x in Y)
    sigma=sum(max(0,len(x)-3) for x in G)
    eps=sum(len(x)==2 for x in G)
    assert eps<=1
    gamma=sum(len(G[x]) for x in Y)
    R={x for x in range(n) if not len(G[x])%2}

    def cut(U):
        return sum(len(G[x]-U) for x in U)

    def complete(U):
        while any(len(g&U)>=2 and v not in U for v,g in enumerate(G)):
            v=next(v for v,g in enumerate(G) if v not in U and len(g&U)>=2)
            U.add(v)
        return U

    C=complete(R.copy())
    N,A=cap(G,C)
    assert N<=5*sigma+3*eps
    if len(R)<=2 and not any(len(G[i]&G[j])>=2 for i,j in combinations(range(n),2)):
        # The two-root case has at most one cycle.
        inside_edges=sum(len(G[x]&C) for x in C)//2
        if len(C)>2:
            assert len(C)<=4 and inside_edges<=len(C)
        assert partitionable(N,A)
        counts["small two-root caps"]+=1
    if verify:
        assert partitionable(n,E)==partitionable(N,A)
        counts["direct partition comparisons"]+=1

    V=Y.copy()
    while True:
        V=complete(V)
        W=set(range(n))-V
        roots={x for x in W if len(G[x]&W)==2}
        assert all(len(G[x]&W) in (2,3) for x in W)
        part=None
        for x in sorted(roots):
            C0=reach(G,roots,x)
            d=Counter(y for u in C0 for y in (G[u]&W)-C0)
            if not d:
                part=C0
                counts["cycle removals"]+=1
                break
            if len(d)==1 and sum(d.values())==2:
                part=C0|set(d)
                counts["one-cubic cycle removals"]+=1
                break
        if not part:
            for x in W-roots:
                C0=reach(G,W,x)
                if len(C0-roots)==2:
                    # With no one-cubic or pure cycles a connected
                    # component having two cubic sites is a theta.
                    part=C0
                    counts["theta removals"]+=1
                    break
        if not part:break
        assert len(part)<=3*(cut(V)-cut(V|part))
        V |= part
    b=cut(V)
    assert len(roots)==b
    assert len(V-Y)<=3*(gamma-b)
    M,B=cap(G,V)
    assert M<=13*sigma+7*eps
    assert len(V-Y)+len(Y-R)+b+6*max(b-1,0)<=30*sigma+14*eps
    if verify:
        assert partitionable(n,E)==partitionable(M,B)
        counts["direct partition comparisons"]+=1
    if priced and W:
        label={v:j for j,v in enumerate(sorted(W))}
        D=[(label[x],label[y]) for x,y in E if x in W and y in W]
        A=graph(len(W),D)
        hot={label[x] for x in roots}
        ps=packing(A,hot)
        fs=[f for f,_,_ in options(len(W),D,hot)]
        coefficient(ps,fs,marks(A,hot))
        counts["moving-root residuals"]+=1
    counts["cut tests"]+=1


def boundary_host(n,E):
    G=graph(n,E)
    B=[i for i in range(n) if len(G[i])==2]
    assert len(B)>=4
    return n+1,E+[(n,i) for i in B]


def main():
    # Controlled residuals, including a pure cycle, a one-cubic cycle
    # joined to a second one-cubic cycle, a theta, and two terminal cores.
    for n,E in [
        (6,[(i,(i+1)%6) for i in range(6)]),
        (6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(2,3)]),
        (6,[(0,1),(1,5),(0,2),(2,5),(0,3),(3,4),(4,5)]),
        (10,[(i,(i+1)%10) for i in range(10)]+[(0,4),(2,7)]),
        (10,[(i,(i+1)%10) for i in range(10)]+[(0,2),(1,6),(3,7)])
    ]:
        if max(map(len,graph(n,E)))>3:continue
        costs(*boundary_host(n,E),priced=True)
    for d in ([4],[4,2],[5,2],[4,4],[4,4,2],[5,5,2],[6,4,2]):
        k=sum(d)
        for z in range(12):
            slots=[k+i for i,a in enumerate(d) for _ in range(a)]
            rng.shuffle(slots)
            E=[(i,(i+1)%k) for i in range(k)]+list(enumerate(slots))
            costs(k+len(d),E,verify=k<=7 and z==0)
    # One common neighbor, then one added neighbor on a triangle.
    E=[(0,2),(1,2),(2,3),(1,3),(0,4),(1,5),(1,6),(3,7)]
    E+=[(4,5),(5,6),(6,7),(4,7)]
    costs(8,E,verify=True)
    print(sorted(counts.items()))
    print("OK")


if __name__=="__main__":
    main()
