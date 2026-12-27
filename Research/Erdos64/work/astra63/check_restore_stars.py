"""Finite tests of the ordered-marker and repeated-end calculations.

The residual graphs have actual root patterns, not a claim that adding
the two deleted stars will yield a dyadic-free cubic graph.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

assert __debug__
stats=Counter()


def power(n):
    return n>0 and not (n&(n-1))


def graph(n,E):
    g=[set() for _ in range(n)]
    for x,y in E:
        g[x].add(y)
        g[y].add(x)
    return g


def routes(g,x,y,K):
    q=[(x,)]
    while q:
        path=q.pop()
        for u in g[path[-1]] & K:
            if u in path:continue
            if u==y:
                yield path+(y,)
            else:
                q.append(path+(u,))


def packing(g,roots):
    todo=set(range(len(g)))
    options=[p for x,y in combinations(sorted(roots),2)
             for p in routes(g,x,y,todo)]

    def visit(k,space,ps):
        yield ps
        for j in range(k,len(options)):
            p=options[j]
            if set(p)<=space:
                yield from visit(j+1,space-set(p),ps+[p])

    return list(visit(0,todo,[]))


def forest(n,E,linear):
    g=graph(n,E)
    if linear and max(map(len,g))>2:return
    unseen=set(range(n))
    components=[]
    while unseen:
        q=[unseen.pop()]
        for v in q:
            for u in g[v]&unseen:
                unseen.remove(u);q.append(u)
        if sum(len(g[v]) for v in q)!=2*len(q)-2:return
        if linear and len(q)>1:
            x=next(v for v in q if len(g[v])==1)
            q=[x]
            while True:
                more=g[q[-1]]-set(q)
                if not more:break
                q.append(more.pop())
        components.append(tuple(q))
    return components,g


def options(n,E,roots):
    for mask in range(1<<len(E)):
        d=[];f=[]
        for j,e in enumerate(E):
            (d if mask>>j&1 else f).append(e)
        linear=forest(n,d,True)
        if linear is None:continue
        complementary=forest(n,f,False)
        if complementary is None:continue
        C,A=complementary
        choices=[]
        for tree in C:
            contacts=roots.intersection(tree)
            if len(contacts)>1:break
            if not contacts and len(tree)%2:break
            if contacts:
                choices.append([tuple(contacts)])
            else:
                choices.append([e for e in f if e[0] in tree])
        else:
            yield linear[0],A,choices


def turns(n,D,F,choice):
    out=[[] for _ in range(n)]
    trails=[]
    for terminals in choice:
        if len(terminals)>1:trails.append(list(terminals))
        seen=set(terminals);q=list(terminals)
        for v in q:
            for u in F[v]-seen:
                out[v].append(u)
                seen.add(u);q.append(u)
    for P in D:
        if len(P)==1:
            x,y=out[P[0]]
        else:
            x,=out[P[0]]
            y,=out[P[-1]]
        trails.append([x]+list(P)+[y])
    return trails


def repair(trails,g,E):
    def count():
        used=[]
        ends=[]
        nbad=0
        for P in trails:
            ends.extend((P[0],P[-1]))
            assert P[0]!=P[-1]
            nbad+=int(P[0] in P[1:-1])+int(P[-1] in P[1:-1])
            used.extend(tuple(sorted(e)) for e in zip(P,P[1:]))
        assert sorted(used)==sorted(tuple(sorted(e)) for e in E)
        assert sorted(ends)==[i for i in range(len(g)) if len(g[i])==3]
        return nbad

    old=count()
    stats["initially nonsimple systems"]+=int(old>0)
    while old:
        found=False
        for i,p in enumerate(trails):
            if found:break
            for V in [p,p[::-1]]:
                if found:break
                if V[0] not in V[1:-1]:continue
                j=V.index(V[0],1)
                for k in range(1,j):
                    a=V[k]
                    if a==V[-1] or len(g[a])<3:continue
                    r=next(t for t,Q in enumerate(trails) if t!=i and a in (Q[0],Q[-1]))
                    Q=trails[r]
                    if Q[0]==a:Q=Q[::-1]
                    x=V[:k+1][::-1]
                    y=V[k:j+1]
                    if Q[0] in x:x,y=y,x
                    assert Q[0] not in x
                    trails[r]=Q+x[1:]
                    trails[i]=y+V[j+1:]
                    found=True
                    break
        assert found
        new=count()
        assert new<old
        old=new
        stats["end repairs"]+=1
    assert all(len(p)==len(set(p)) for p in trails)


def marker(live,K,g):
    if len(live)<2:
        return None,None
    q=[p for x,y in combinations(live,2) for p in routes(g,x,y,K)]
    if not q:return None,None
    if len(live)==2:
        return None,live[0]
    for p in sorted(q,key=len):
        for Q in (p,p[::-1]):
            third,=set(live)-{Q[0],Q[-1]}
            if third not in Q and third not in g[Q[-1]]:
                assert len(Q)==2 or Q[-1] not in g[Q[0]]
                return Q,third
    # The only possible unused case is one connected pair.
    assert len({u for p in q for u in p if u in live})==2
    return None,q[0][0]


def coefficient(Q,protected,red,forests,packs,K,g,live):
    # Use direct binary assignments, summing over flags to extract the
    # joint squarefree monomial. Each marker uses its own private word.
    k=len(Q)
    total=0
    for u in range(1+int(protected is not None)):
        @lru_cache(None)
        def Bstar(w):
            if not w:return 1
            if (w[0]==red)!=(w[-1]==red):return 0
            return int(power(len(w)) if w[0]==red else power(len(w)+1))

        @lru_cache(None)
        def B0(w):
            t=Bstar(w)
            if u and len(w)>=len(protected):
                if w[:len(protected)]==protected:
                    t ^= Bstar(w[len(protected):])
                if w[::-1][:len(protected)]==protected:
                    t ^= Bstar(w[:-len(protected)])
            return t

        @lru_cache(None)
        def A0(w):
            if not w:return 1
            return sum(B0(w[:j])*A0(w[j:]) for j in range(1,len(w)+1))%2

        def value(w,seq):
            d={0}
            for i,z in enumerate(seq):
                if callable(z):
                    nxt=set()
                    for a in d:
                        for b in range(a,len(w)+1):
                            if z(w[a:b]):nxt.symmetric_difference_update({b})
                    d=nxt
                else:
                    nxt=set(d)
                    for a in d:
                        if w[a:a+len(z)]==z:nxt.symmetric_difference_update({a+len(z)})
                    d=nxt
            return int(len(w) in d)

        extract=0
        for flags in range(1<<k):
            M=[p for j,p in enumerate(Q) if flags>>j&1]
            seqA=M[::-1]+[A0]+[p[::-1] for p in M]
            seqB=[p[::-1] for p in M[::-1]]+[B0]+M

            @lru_cache(None)
            def A(w):
                t=value(w,seqA)
                assert t==value(w[::-1],seqA)
                return t

            @lru_cache(None)
            def B(w):
                t=value(w,seqB)
                assert t==value(w[::-1],seqB)
                return t

            left=sum(all(A(p) for p in D) for D,_,_ in forests)%2
            right=sum(all(B(p) for p in P) for P in packs)%2
            assert left==right
            extract ^= left
            stats["weighted evaluations"]+=1
        direct=1
        for a,b in combinations(live,2):
            for path in routes(g,a,b,K):
                direct ^= B0(path)
        assert direct==extract
        total ^= extract
    assert total==1

def inspect(n,chords,Q):
    E=[(i,(i+1)%n) for i in range(n)]+list(chords)
    g=graph(n,E)
    for x,y in E:
        for p in routes(g,x,y,set(range(n))):
            assert len(p)==2 or not power(len(p))
    roots={i for i in range(n) if len(g[i])==2}
    assert all(len(g[x]&roots)<=1 for x in roots)
    marked=set().union(*Q)
    assert sum(map(len,Q))==len(marked)
    ends={x for p in Q for x in (p[0],p[-1])}
    assert roots==ends
    K=set(range(n))-marked
    live=[x for p in Q for x in g[p[0]]&K]
    assert len(live)==len(set(live))
    assert all(not g[p[0]]&(roots-set(p)) for p in Q)
    assert all(len(p)==2 or p[-1] not in g[p[0]] for p in Q)
    protected,red=marker(live,K,g)
    fs=list(options(n,E,roots))
    ps=packing(g,roots)
    coefficient(Q,protected,red,fs,ps,K,g,live)
    print("n,roots,live,extra marker,forest count",n,len(roots),len(live),protected,len(fs))
    stats["linear forests"]+=len(fs)
    for D,F,orders in fs:
        for selection in product(*orders):
            T=turns(n,D,F,selection)
            repair(T,g,E)
            stats["trail systems"]+=1


def test_extension():
    # Only the residual calculation. Take x_1,x_2 adjacent, with an
    # extension from x_2 through y to x_3, and test the reverse labels too.
    for d in range(2,8):
        E=[(i,i+1) for i in range(d+1)]
        g=graph(d+2,E)
        K=set(range(d+2))
        live=[0,1,d+1]
        R,red=marker(live,K,g)
        assert R==(0,1) and red==d+1
        val=0
        for a,b in combinations(live,2):
            for w in routes(g,a,b,K):
                if w[:2]==R:
                    tail=w[2:]
                    val^=int(not tail or (tail[0]==red)==(tail[-1]==red))
        assert val==1
        stats["marked extensions"]+=1


def main():
    inspect(10,((0,2),(1,6),(3,7)),[(4,5),(8,9)])
    for P in [[(1,2,3),(5,6),(8,9)],[(1,0,4,3),(5,6),(8,9)],
              [(1,0,4,3),(5,6),(9,8)],[(1,0,4,5),(3,2,7,6),(8,9)]]:
        inspect(10,((0,4),(2,7)),P)
    inspect(12,((0,4),(1,7),(2,10)),[(3,4,0,11),(6,5),(9,8)])
    test_extension()
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
