"""Checks of the independent-root interpolation and forest calculation.
The high-degree fixtures deliberately allow open trails that repeat sites.
"""
from itertools import combinations,product
from functools import lru_cache
from collections import Counter

assert __debug__
stats=Counter()


def p2(a):
    return a>0 and not a&(a-1)


def local(items):
    if not items:
        yield ()
    elif len(items)%2:
        for i,x in enumerate(items):
            yield from local(items[:i]+items[i+1:])
    else:
        for j in range(1,len(items)):
            for r in local(items[1:j]+items[j+1:]):
                yield ((items[0],items[j]),)+r


def data(n,E):
    adj=[{} for _ in range(n)]
    for i,(a,b) in enumerate(E):
        assert a!=b and b not in adj[a]
        adj[a][b]=adj[b][a]=i
    return adj


def systems(n,E,R):
    # Test the F rules, enumerate all turn pairings on D and follow
    # every loose incidence once. Reject closed components.
    for S in range(1<<len(E)):
        F=list(range(n))
        inc=[[] for _ in range(n)]
        for i,(a,b) in enumerate(E):
            if S>>i&1:
                inc[a].append(i);inc[b].append(i)
            else:
                u,v=F[a],F[b]
                if u==v:break
                F=[u if x==v else x for x in F]
        else:
            labels=[F[i] for i in R]
            if len(labels)!=len(set(labels)):continue
            parity=Counter(F[i] for i in range(n) if len(inc[i])%2)
            if any(x not in labels and p%2 for x,p in parity.items()):continue
            for choices in product(*(list(local(t)) for t in inc)):
                rem={i for i in range(len(E)) if S>>i&1}
                mate={}
                for v,c in enumerate(choices):
                    for i,j in c:
                        mate[v,i]=j
                        mate[v,j]=i
                words=[]
                for v in range(n):
                    for i in inc[v]:
                        if (v,i) in mate or i not in rem:continue
                        p=[v];e=i
                        while True:
                            a,b=E[e]
                            assert p[-1] in {a,b}
                            rem.remove(e)
                            p.append(a+b-p[-1])
                            if (p[-1],e) not in mate:break
                            e=mate[p[-1],e]
                        assert p[0]!=p[-1]
                        words.append(tuple(p))
                if not rem:
                    yield words


def allwords(adj,R):
    W=[]
    for v in sorted(R):
        q=[((v,),frozenset())]
        while q:
            p,used=q.pop()
            for x,i in adj[p[-1]].items():
                if i in used:continue
                add=p+(x,)
                if x in R and x>v:
                    W.append((add,used|{i}))
                q.append((add,used|{i}))
    return W


def formulas(R,requested,swap):
    # A nonempty mark can occur at most once at either end of a
    # physical trail. Test the actual recurrence in both directions.
    def B0(w):
        return int(not w or p2(len(w)+(not swap)))

    def A0(w):
        return int(not w or p2(len(w)+swap))

    @lru_cache(None)
    def M(w):
        if w[0] not in R or w[-1] not in R or w[0]>=w[-1]:
            return 0
        return B(w,True)^int(w in requested)

    @lru_cache(None)
    def B(w,proper=False):
        b=B0(w)
        n=len(w)
        for i in range(2,n+1):
            if i<n or not proper:
                b^=M(w[:i])*B0(w[i:])
                b^=M(w[n-i:][::-1])*B0(w[:n-i])
            for j in range(i,n-1):
                b^=M(w[:i])*B0(w[i:j])*M(w[j:][::-1])
        return b

    @lru_cache(None)
    def A(w,restrict=False):
        n=len(w)
        a=A0(w) if (not restrict or len(set(w))==n) else 0
        for i in range(2,n+1):
            a^=M(w[:i][::-1])*A0(w[i:])
            a^=M(w[n-i:])*A0(w[:n-i])
            for j in range(i,n-1):
                a^=M(w[:i][::-1])*A0(w[i:j])*M(w[j:])
        return a

    return A,B,M


def test(n,E,root_list):
    adj=data(n,E)
    # Explicitly exclude simple dyadics in the sample.
    for v in range(n):
        q=[(v,)]
        while q:
            P=q.pop()
            for w in adj[P[-1]]:
                if w==v and len(P)>=3:assert not p2(len(P))
                if w not in P and w>v:q.append(P+(w,))

    for R in root_list:
        assert all(not(set(adj[i])&R) for i in R)
        words=allwords(adj,R)
        samples=list(systems(n,E,R))
        assert samples
        stats["forest trails"]+=len(samples)
        stats["nonsimple choices"]+=sum(any(len(set(w))<len(w) for w in g)
                                         for g in samples)
        sets=[(w,U) for w,U in words if len(w)==len(set(w))]
        sets=sorted(sets,key=lambda item:(len(item[0]),item[0]))
        flexible=[(w,U) for w,U in words if len(w)!=len(set(w))]
        chosen=[]
        for w,U in sets:
            if all(not U.intersection(active) and
                   {w[0],w[-1]}.isdisjoint((p[0],p[-1]))
                   for p,active in chosen):
                chosen.append((w,U))
            if len(chosen)==3:break
        inventory=chosen[:]
        for x in (flexible+sets):
            if len(inventory)>=4:break
            if x not in inventory:inventory.append(x)
        if len(chosen)>1:
            stats["simultaneous prescriptions"]+=1
            if any(set(x[0][1:-1])&set(y[0][1:-1])
                   for x,y in combinations(chosen,2)):
                stats["shared internal sites"]+=1
        for swap in (False,True):
            extraction=0
            for bits in range(1<<len(inventory)):
                active=[r for j,r in enumerate(inventory) if bits>>j&1]
                expected=0
                for use in range(1<<len(active)):
                    take=[p for j,p in enumerate(active) if use>>j&1]
                    if all(not U&V and set((w[0],w[-1])).isdisjoint((p[0],p[-1]))
                           for (w,U),(p,V) in combinations(take,2)):
                        expected^=1
                requested={w for w,_ in active}
                A,B,M=formulas(R,requested,swap)
                for w,_ in words:
                    assert B(w)==int(w in requested)==B(w[::-1])
                    stats["root trail values"]+=1
                for restrict in (False,True):
                    got=sum(all(A(w,restrict) for w in sample) for sample in samples)%2
                    assert got==expected,(n,R,swap,bits,got,expected)
                    stats["joint evaluations"]+=1
                if bits < 1<<len(chosen):extraction^=got
            assert extraction==1

def main():
    for d in (3,4,5,6):
        test(d+1,[(0,i) for i in range(1,d+1)],
             [set(range(1,d+1)),{0},set()])
    test(7,[(0,i) for i in range(1,7)]+[(1,2),(3,4)],
         [{1,3,5,6},{5,6},{1,4}])
    test(8,[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0),(0,5),(1,6),(3,7)],
         [{2,4,5,6,7},{5,6,7},{0,6,7}])
    test(9,[(i,(i+1)%5) for i in range(5)]+
         [(0,5),(5,6),(6,0),(2,7),(7,8),(8,2)],
         [{0,2},{1,3,5,7},{3,6,8}])
    test(7,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,2),(2,6)],
         [{0,3,6},{1,4,6}])
    assert stats["shared internal sites"] and stats["nonsimple choices"]
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
