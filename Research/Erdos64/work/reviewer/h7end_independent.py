"""A standard-library covering census of cubic end blocks, independent of nauty.

Suppress the one deficit and enumerate every labelled cyclic 2-factor up to
permutation, then every complementary perfect matching up to symmetries of
this fixed factor. Graphs with multiple 2-factors may be tested repeatedly.
"""
from collections import Counter
from itertools import combinations

BAD={1,3,5,6,7}


def parts(n,least=2):
    if n==0:yield ()
    for k in range(least,n+1):
        for tail in parts(n-k,k):yield (k,)+tail


def matchings(vs):
    if not vs:yield ();return
    a=vs[0]
    for j in range(1,len(vs)):
        for rest in matchings(vs[1:j]+vs[j+1:]):yield ((a,vs[j]),)+rest


def factor_reps(part):
    n=sum(part);groups=[];E=[];generators=[]
    for k in part:
        lo=sum(map(len,groups));C=list(range(lo,lo+k));groups.append(C)
        E.extend(tuple(sorted((x,y))) for x,y in zip(C,C[1:]+C[:1]))
        for perm in (C[1:]+C[:1],C[::-1]):
            p=list(range(n));p[lo:lo+k]=perm;generators.append(p)
    for A,B in zip(groups,groups[1:]):
        if len(A)==len(B):
            p=list(range(n))
            for a,b in zip(A,B):p[a],p[b]=b,a
            generators.append(p)
    for p in generators:
        assert sorted(p)==list(range(n))
        assert Counter(tuple(sorted((p[a],p[b]))) for a,b in E)==Counter(E)
    lookup=[{(a,b):tuple(sorted((p[a],p[b]))) for a,b in combinations(range(n),2)} for p in generators]
    used=set()
    for M in matchings(tuple(range(n))):
        if M in used:continue
        used.add(M);stack=[M]
        while stack:
            R=stack.pop()
            for T in lookup:
                q=tuple(sorted(T[e] for e in R))
                if q not in used:used.add(q);stack.append(q)
        yield E+list(M)
    total=1
    for i in range(1,n,2):total*=i
    assert len(used)==total


def biconnected(g):
    for skip in range(len(g)):
        s=int(skip==0);seen={s,skip};todo=[s]
        for v in todo:
            for w in g[v]:
                if w not in seen:seen.add(w);todo.append(w)
        if len(seen)!=len(g):return False
    return True


def admissible(g,a,one):
    n=len(g);good=(1<<n)-1
    todo=[(a,-1,0,0)]
    while todo and good:
        u,prev,d,internal=todo.pop()
        for w in g[u]:
            if w==prev:continue
            h=d+1
            if w==a:
                if h in BAD:
                    if one:return False
                    # A second active vertex must occur inside this return.
                    good&=internal
            else:
                bit=1<<w
                if (not one) and h in BAD and not internal&bit:good&=~bit
                if h<7:todo.append((w,u,h,internal|bit))
    return True if one else good&~(1<<a)


def scan(n,t):
    z=n-1;hist=Counter();survivors=[]
    for part in parts(z):
        if part.count(2)>1:continue # two parallel pairs cannot both disappear
        hist['partitions']+=1
        for edges in factor_reps(part):
            hist['matching representatives']+=1
            mult=Counter(edges);double=[e for e,m in mult.items() if m==2]
            if max(mult.values())>2 or len(double)>1:continue
            for special in double or mult:
                g=[set() for _ in range(n)]
                for u,v in mult:g[u].add(v);g[v].add(u)
                u,v=special
                if not double:g[u].remove(v);g[v].remove(u)
                for h in (u,v):g[z].add(h);g[h].add(z)
                assert [len(x) for x in g]==[3]*z+[2]
                if not biconnected(g):continue
                hist['labelled ends']+=1
                if t==1:
                    hist['active choices']+=n
                    for a in range(n):
                        if admissible(g,a,True):survivors.append((g,a))
                else:
                    poss=[admissible(g,a,False) for a in range(n)]
                    for a,b in combinations(range(n),2):
                        hist['active choices']+=1
                        if (poss[a]>>b&1) and (poss[b]>>a&1):
                            hist['passed walking constraints']+=1
                            if len(g[a]&g[b])<3:survivors.append((g,a,b))
    assert not survivors,survivors[:1]
    print(n,t,dict(hist),flush=True)
    return hist


if __name__=='__main__':
    assert __debug__
    scan(5,1);scan(13,2)
