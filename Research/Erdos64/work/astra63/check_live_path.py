"""A finite projection onto positions of one longest terminal path.

Input is a maximum m and an allowed set of savings from m.  No graph-order
cutoff or one-defect assumption is used.  Survival is only a necessary test.
Run with python -B check_live_path.py.
"""
from collections import Counter
from itertools import combinations, product


TARGET={8,9,12,13,18,19,22,30,31}


def positions(X):
    while X:
        b=X&-X
        yield b.bit_length()-1
        X^=b


def records(m,K):
    # Each entry (a,b,h) is a genuine route of cost h between positions a,b.
    for a,b in combinations(range(m+1),2):
        d=b-a
        if d>=2 and d-1 in K:
            yield ((a,b,1),)
        # A component with just two distinct contacts has two prices
        # at distance at least two. Keep its two extremes.
        H=[h for h in range(2,d+1) if d-h in K]
        for h,j in combinations(H,2):
            if j>=h+2:
                yield ((a,b,h),(a,b,j))
    # Three distances of a tripod determine its three leg lengths.
    for a,b,c in combinations(range(m+1),3):
        if b-a<3 or c-b<3: continue
        for i,j,k in product(sorted(K), repeat=3):
            ab,bc,ac=b-a-i,c-b-j,c-a-k
            v=ab+bc-ac
            if v>0 and not v%2 and min(ab,bc)>v//2:
                yield ((a,b,ab),(b,c,bc),(a,c,ac))


def compatible(K,E,F):
    (a,b,h),(c,d,j)=sorted((E,F))
    if b>c and h+j+(c-a)+abs(d-b)==4:
        return False
    if b<=c:
        # Both forward substitutions.
        return b-a+d-c-h-j in K
    if a<c<b<d:
        # Go a to b, backward to c, then c to d.
        return c-a+d-b-h-j in K
    return True


def project(L, *, verbose=True):
    m=max(L)
    K={m-x for x in L}
    assert min(L)>0 and m>=2
    W=list(records(m,K))
    all_sites=(1<<m)-2
    active=(1<<len(W))-1
    at=[0]*(m+1)
    using={}
    tips=[]
    for i,T in enumerate(W):
        X=0
        for e in T:
            using[e]=using.get(e,0)|(1<<i)
            for v in e[:2]:
                at[v]|=1<<i
                X|=1<<v
        tips.append(X)
    if verbose:
        print("m",m,"K",sorted(K))
        print("records",len(W),dict(sorted(Counter(map(len,W)).items())),"individual routes",len(using))

    # Conflict bitsets for witnesses from different owners.
    ban={e:0 for e in using}
    for e,f in combinations(using,2):
        if not compatible(K,e,f):
            ban[e]|=using[f]
            ban[f]|=using[e]
    allowed=[]
    for i,T in enumerate(W):
        mask=active^(1<<i)
        for e in T:
            mask&=~ban[e]
        # Two independent routes of equal length two on a common pair
        # would make a square. Distinct triples may name the same route.
        for e in T:
            if e[2]==2: mask&=~using[e]
        allowed.append(mask)
    del ban,using

    # Reduce to a fixed point.  A possible fourth contact needs surviving
    # triples with all three original pairs, one pair at a time.
    coverage=[0]*len(W)
    trace=[]
    while active:
        extras={}
        for i in positions(active):
            if len(W[i])==3:
                for e in W[i]:
                    extras[e]=extras.get(e,0)|tips[i]
        kill=0
        for i in positions(active):
            cover=tips[i]
            if len(W[i])==3:
                a,b,c=W[i]
                cover|=extras[a]&extras[b]&extras[c]
            coverage[i]=cover
            candidates=active&allowed[i]
            if any(not (candidates&at[v]) for v in positions(all_sites&~cover)):
                kill|=1<<i
        trace.append((active.bit_count(),kill.bit_count()))
        if not kill:break
        active^=kill
    if verbose:
        print("active, removed",trace)
        print("surviving records",active.bit_count(),
              dict(sorted(Counter(coverage[i].bit_count() for i in positions(active)).items())))

    counts=Counter()
    def dfs(needed, remaining, depth):
        counts[depth]+=1
        if not needed:return ()
        v=min(positions(needed), key=lambda x:(at[x]&remaining).bit_count())
        for i in positions(remaining&at[v]):
            tail=dfs(needed&~coverage[i],remaining&allowed[i],depth+1)
            if tail is not None:return (i,)+tail
        return None
    sol=dfs(all_sites,active,0)
    if verbose:
        print("cover visits by depth",dict(sorted(counts.items())))
        print("cover",None if sol is None else [W[i] for i in sol])
    return sol is not None


def controls():
    # Three square-free positive controls: Petersen minus an edge, Heawood
    # minus an edge, two Petersen branches in parallel between fresh ports.
    def petersen(a=0):
        return [(a+i,a+(i+1)%5) for i in range(5)]+[
            (a+5+i,a+5+(i+2)%5) for i in range(5)]+[
            (a+i,a+5+i) for i in range(1,5)]
    H=[(x,7+((x+k)%7)) for x in range(7) for k in (0,1,3) if x or k]
    for name,E,s,t in [
        ("Petersen",petersen(),0,5),
        ("Heawood",H,0,7),
        ("two branches",petersen()+petersen(10)+[(20,0),(20,10),(21,5),(21,15)],20,21)
    ]:
        V=set().union(*map(set,E))
        A={v:set() for v in V}
        for x,y in E:A[x].add(y);A[y].add(x)
        assert all(len(A[x])==(2 if x in (s,t) else 3) for x in V)
        assert all(len(A[x]&A[y])<=1 for x,y in combinations(V,2))
        for cut in V:
            seen={next(x for x in V if x!=cut)}
            Q=list(seen)
            for x in Q:
                for v in A[x]:
                    if v!=cut and v not in seen:Q.append(v);seen.add(v)
            assert len(seen)==len(V)-1
        lengths=set()
        def visit(u,path):
            if u==t:
                lengths.add(len(path)-1);return
            for x in A[u]-path:visit(x,path|{x})
        visit(s,{s})
        assert project(lengths,verbose=False)
        print("positive",name,sorted(lengths))


if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    controls()
    for m in sorted(TARGET):
        assert not project({x for x in TARGET if x<=m})
