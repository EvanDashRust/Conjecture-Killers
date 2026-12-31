"""Finite checks of partitioning, compression and charge arithmetic.
These are synthetic graph and sumset tests, not tests of the finite N.
"""
from itertools import combinations, product
from random import Random
rng=Random(913091)


def paths(G,u,v,allowed):
    todo=[(u,)]
    while todo:
        p=todo.pop()
        for w in G[p[-1]]:
            if w in p:continue
            if w==v:
                yield p+(v,)
            elif w in allowed:
                todo.append(p+(w,))


def connected(G,U):
    if not U:return False
    q=[min(U)]
    seen=set(q)
    while q:
        x=q.pop()
        more=(G[x]&U)-seen
        q.extend(more)
        seen.update(more)
    return seen==U


def boundary(G,S):
    return set().union(*(G[u] for u in S))-S


def candidates(G,marked):
    free=sorted(set(G)-marked)
    for k in range(1,len(free)+1):
        for seq in combinations(free,k):
            U=frozenset(seq)
            if connected(G,U):
                B=boundary(G,U)
                if len(B)<2:
                    yield U,B,None
                elif len(B)==2:
                    x,y=sorted(B)
                    menu={len(p)-1 for p in paths(G,x,y,U) if len(p)>2}
                    assert menu
                    yield U,B,max(menu)


def check(G,marks):
    S=list(candidates(G,marks))
    if any(p is None for _,_,p in S):return 0,0,0
    maximal=[(U,B) for U,B,p in S if not any(U<V for V,D,w in S)]
    for (U,B),(V,D) in combinations(maximal,2):
        assert not (U&V or U&D or V&B)
    alive=set(G)-set().union(*(U for U,B in maximal))
    F={v:G[v]&alive for v in alive}
    for U,B in maximal:
        x,y=sorted(B)
        F[x].add(y)
        F[y].add(x)
    assert not list(candidates(F,marks))
    minimal=0
    for J in range(1,7):
        big=[(U,B) for U,B,p in S if p>J]
        for U,B in big:
            if any(V<U for V,D in big):continue
            X=U|B
            K={v:G[v]&X for v in X}
            for v in B:K[v]=K[v]-B
            for u in U:
                assert all(p is not None and p<=J for V,D,p in candidates(K,B|{u}))
            minimal+=1
    return 1,len(maximal),minimal


def test_graph():
    counts=[0]*3
    for _ in range(1400):
        n=rng.randrange(5,11)
        G={v:set() for v in range(n)}
        def ad(x,y):
            G[x].add(y)
            G[y].add(x)
        for x in range(n):
            ad(x,(x+1)%n)
        for x,y in combinations(range(n),2):
            if rng.random()<.16:ad(x,y)
        marks={v for v in G if len(G[v])<3}|set(rng.sample(list(G),3))
        counts=[u+v for u,v in zip(counts,check(G,marks))]
    assert min(counts)>0
    return counts


def test_folds():
    total=0
    for _ in range(400):
        A=set()
        pairs=[set(rng.sample(range(20),rng.randint(0,2))) for _ in range(50)]
        pending=set(range(len(pairs)))
        for j in range(3):
            assert all(len(pairs[i]-A)<=2-j for i in pending)
            new=set()
            dropped=set()
            for i in sorted(pending):
                visible=pairs[i]-A
                witness={x for x in visible if rng.randrange(2)}
                if witness&new:continue
                new |= visible
                dropped.add(i)
            pending-=dropped
            A |= new
            total+=len(dropped)
        assert not pending
    return total


def sumsets():
    checks=0
    for _ in range(600):
        D=rng.randrange(3,12)
        k=rng.randrange(4*D,6*D)
        sets=[]
        for _ in range(k):
            x=rng.randrange(1,D)
            menu={x,x+1}
            menu.update(rng.randint(1,D) for u in range(3))
            sets.append(menu)
        allvals={0}
        for menu in sets:
            allvals={v+w for v in allvals for w in menu}
        lo=sum(map(min,sets))+D*D
        hi=sum(map(max,sets))-D*D
        assert all(z in allvals for z in range(lo,hi+1))
        checks+=lo<=hi
    return checks


if __name__=="__main__":
    print("graphs, maximal sets, minimal-price sets", *test_graph())
    print("discarded supports in three-round fold tests",test_folds())
    print("nonempty interval claims exercised",sumsets())
