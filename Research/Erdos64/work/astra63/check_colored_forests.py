"""Finite tests for nonuniform path alphabets. Standard library only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

assert __debug__
stats = Counter()
rng = Random(8321260)


def power(n):
    return n>0 and n&(n-1)==0


def subsets(s):
    i=s
    while True:
        yield i
        if not i:
            break
        i=(i-1)&s


def inspect(n,E):
    adjacent=[set() for _ in range(n)]
    for i,j in E:
        adjacent[i].add(j)
        adjacent[j].add(i)
    todo=set(range(n))
    trees=[]
    linear=[]
    while todo:
        part=[todo.pop()]
        for x in part:
            for y in todo.intersection(adjacent[x]):
                todo.remove(y);part.append(y)
        edges=sum(len(adjacent[v]) for v in part)//2
        if edges==len(part)-1:
            trees.append(sum(1<<i for i in part))
        if edges and edges==len(part)-1 and max(len(adjacent[v]) for v in part)<=2:
            x=next(i for i in part if len(adjacent[i])==1)
            path=[x]
            while True:
                more=adjacent[path[-1]]-set(path)
                if not more:break
                path.append(more.pop())
            linear.append(tuple(path))
    forest=(trees if len(trees)==n-len(E) and
            sum(t.bit_count() for t in trees)==n else None)
    if sum(len(p)-1 for p in linear)!=len(E):linear=None
    return adjacent,forest,linear


def boundary(adj):
    return sum(1<<i for i,g in enumerate(adj) if len(g)%2)


def closed(n,E,allgraphs=True):
    m=len(E); F=(1<<m)-1
    odd=[];forests=[];cycles=[];paths=[]
    for s in range(F+1):
        A,trs,lin=inspect(n,[e for j,e in enumerate(E) if s>>j&1])
        odd.append(boundary(A))
        forests.append(trs)
        l=s.bit_count()
        if lin and len(lin)==1:
            if power(l+1) or power(l+2):
                paths.append(s)
        if s and power(l) and not odd[-1] and max(map(len,A))==2:
            # Be sure this is a single circuit.
            v=next(i for i,a in enumerate(A) if a)
            Q=[v]
            for i in Q:
                Q.extend(x for x in A[i] if x not in Q)
            if len(Q)==l:cycles.append(s)
    C=[1]+[0]*F
    for s in range(1,F+1):
        C[s]=sum(C[s^c] for c in cycles if c&s==c and c&(s&-s))%2
    targets=[]
    for S in (range(F+1) if allgraphs else [F]):
        feasible=[]
        value=0
        for D in subsets(S):
            value^=C[D]
            trees=forests[S^D]
            if trees is not None and all((x&odd[S]).bit_count()%2==0 for x in trees):
                feasible.append(D)
        targets.append((feasible,value))

    for red in range(1<<n):
        allowed=[p for p in paths if (not(odd[p]&red) and power(p.bit_count()+1))
                 or (odd[p]&red==odd[p] and power(p.bit_count()+2))]
        dp=[1]+[0]*F
        for D in range(1,F+1):
            for p in allowed:
                if p&D==p and p&(D&-D) and not odd[p]&odd[D^p]:
                    dp[D]^=dp[D^p]
        for feasible,value in targets:
            assert sum(dp[s] for s in feasible)%2==value
            stats["closed color systems"]+=1


def admissible(n,E,s,t):
    A,_,_=inspect(n,E)
    hot=boundary(A)^(1<<s)^(1<<t)
    out=[]
    for mask in range(1<<len(E)):
        F=[];D=[]
        for j,e in enumerate(E):
            (D if mask>>j&1 else F).append(e)
        _,trees,_=inspect(n,F)
        if trees is None or any((h&hot).bit_count()%2 for h in trees):
            continue
        _,_,linear=inspect(n,D)
        if linear is not None:
            out.append(tuple(linear))
    stats["eligible forests"]+=len(out)
    return out


def simple(A,s,t):
    q=[(s,)]
    while q:
        p=q.pop()
        if p[-1]==t:
            yield p
        else:
            for x in A[p[-1]]-set(p):
                q.append(p+(x,))


def factor_value(word,sites,sizes,bits):
    # Multiply M_k ... M_1 A M_1^* ... M_k^* by cuts of the given word.
    stages={0}
    m=len(word)
    for reverse,ids in [(False,reversed(range(len(sites)))),
                        (True,range(len(sites)))]:
        if reverse:
            nxt=set()
            for a in stages:
                for b in range(a,m+1):
                    if a==b or power(b-a):nxt.symmetric_difference_update({b})
            stages=nxt
        for i in ids:
            if not(bits>>i&1):continue
            nxt=set(stages)
            for a in stages:
                b=a+sizes[i]
                if b<=m and word[b-1 if reverse else a]==sites[i]:
                    nxt.symmetric_difference_update({b})
            stages=nxt
    return int(m in stages)


def test_ordered(forests,paths,sites,sizes):
    positions=[];total=0
    for d in sizes:positions.append(total);total+=d
    def hits(w):
        if len(w)!=total:return False
        return all(w[p]==site for p,site in zip(positions,sites))
    expected=sum(hits(p) for p in paths)%2
    value=0
    for flags in range(1<<len(sites)):
        @lru_cache(None)
        def evaluate(w):
            z=factor_value(w,sites,sizes,flags)
            assert z==factor_value(w[::-1],sites,sizes,flags)
            return z
        value ^= sum(all(evaluate(p) for p in sub) for sub in forests)%2
    assert expected==value,(sites,sizes,paths,value)
    stats["ordered coefficients"]+=1
    stats["positive ordered"]+=expected

def test_even(forests,paths,marked):
    # The final path vertex (a fresh leaf) must occupy the final odd position.
    val=0
    for red in subsets(marked):
        @lru_cache(None)
        def weight(w):
            m=len(w)
            x=red>>w[0]&1
            y=red>>w[-1]&1
            return (int(power(m)) ^ ((x^y)*int(m==2 or power(m-2))) ^
                    ((x&y)*int(m>=4 and (m==4 or power(m-4)))))
        val^=sum(all(weight(w) for w in system) for system in forests)%2
    count=sum(sum(1<<i for i in p[::2])==marked and len(p)%2==0 for p in paths)
    assert val==count%2
    stats["unordered marked sets"]+=1
    stats["positive unordered"]+=val


def open_checks(n,E):
    A,_,_=inspect(n,E)
    assert max(map(len,A))<=3
    for s,t in combinations([j for j in range(n) if len(A[j])<=2],2):
        forests=admissible(n,E,s,t)
        paths=list(simple(A,s,t))
        for d in range(1,n+1):
            actual=sum(len(p)==d+1 for p in paths)%2
            def single(system):
                have=False
                for p in system:
                    if s in (p[0],p[-1]):
                        if len(p)!=d+1 and not power(len(p)-d-1):return False
                        have=True
                    elif not power(len(p)):return False
                return have
            assert sum(single(a) for a in forests)%2==actual
            stats["exact length checks"]+=1
        for path in paths:
            if len(path)>=3:
                positions=[0]+list(range(2,len(path)))
                sites=[path[i] for i in positions]
                sizes=[2]+[1]*(len(sites)-1)
                test_ordered(forests,paths,sites,sizes)
                if len(sites)>=3:
                    sites[1],sites[2]=sites[2],sites[1]
                    test_ordered(forests,paths,sites,sizes)
            for _ in range(2):
                positions=[0]+[i for i in range(2,len(path)) if rng.randrange(2)]
                sizes=[b-a for a,b in zip(positions,positions[1:]+[len(path)])]
                sites=[path[i] for i in positions]
                test_ordered(forests,paths,sites,sizes)
        if n<=7:
            extended=admissible(n+1,E+[(t,n)],s,n)
            for flags in range(1<<n):
                if flags>>s&1 and flags>>t&1 and power(flags.bit_count()):
                    test_even(extended,[p+(n,) for p in paths],flags)


def main():
    for n in range(1,6):
        closed(n,list(combinations(range(n),2)))
    closed(7,[(0,x) for x in range(1,7)]+[(1,2),(3,4),(5,6)])
    closed(8,[(i,i^(1<<j)) for i in range(8) for j in range(3) if i<(i^(1<<j))],False)
    for n in (3,5,6,7):
        open_checks(n,[(i,(i+1)%n) for i in range(n)])
    for mask in (380208,439472):
        open_checks(7,[e for i,e in enumerate(combinations(range(7),2))
                       if mask>>i&1])
    print(sorted(stats.items()))
    print("OK")


if __name__=="__main__":
    main()
