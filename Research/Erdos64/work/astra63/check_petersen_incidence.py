"""Exact all-root test on the subdivided Petersen control. Python 3.10+, no imports outside stdlib."""
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from functools import cache

assert __debug__
n=15
E=[e for i in range(5) for e in [(i,(i+1)%5),(i,5+i),(5+i,10+i),(10+i,5+(i+2)%5)]]
G=[set() for _ in range(n)]
for u,v in E:
    assert u!=v and u not in G[v]
    G[u].add(v)
    G[v].add(u)
G=tuple(tuple(sorted(a)) for a in G)
T=tuple(range(10,15))
assert [len(N) for N in G]==[3]*10+[2]*5
assert all(not (set(G[x])&set(T)) for x in T)

def dyad(k):return k>=4 and not k&(k-1)
def connected(g,removed):
    todo=[next(i for i in range(len(g)) if i not in removed)]
    seen=set(todo)|set(removed)
    for x in todo:
        for y in g[x]:
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)==len(g)

@cache
def paths(s,t):
    def dfs(a,P):
        if a==t:
            yield P
            return
        for b in G[a]:
            if b not in P:yield from dfs(b,P+(b,))
    return tuple(dfs(s,(s,)))

def subset_check():
    # Compute all simple path counts by states (used vertices, first neighbor, predecessor, end).
    for s in range(n):
        A=Counter({((1<<s)|(1<<u),u,s,u):1 for u in G[s]})
        M=Counter()
        while A:
            B=Counter()
            for (U,a,b,t),k in A.items():
                M[t,a,b,U.bit_count()-1]+=k
                for y in G[t]:
                    if not U>>y&1:B[U|1<<y,a,t,y]+=k
            A=B
        assert M==Counter((t,P[1],P[-2],len(P)-1) for t in range(n) if s!=t for P in paths(s,t))

def cycle_check():
    # Smallest starting label and one cyclic orientation.
    OUT=Counter()
    for s in range(n):
        def extend(P):
            x=P[-1]
            if s in G[x] and len(P)>=3 and P[1]<x:OUT[len(P)]+=1
            for y in G[x]:
                if y>s and y not in P:extend(P+(y,))
        extend((s,))
    assert OUT=={5:1,6:5,7:10,9:5,10:11,11:5,12:15,13:5}
    assert not any(map(dyad,OUT))
    # Check the counts independently by opening at directed edges.
    assert Counter(len(P) for s in range(n) for t in G[s] for P in paths(s,t) if len(P)>2)=={
        k:2*k*v for k,v in OUT.items()}
    print("cycle length and count",sorted(OUT.items()))
    Q=[(x,v,y) for v in range(n) for x,y in combinations(G[v],2)]
    for x,v,y in Q:
        lengths={len(P)+1 for P in paths(x,y) if v not in P}
        assert {5,9}&lengths and {6,10}&lengths
    print("turns with both D+1 and D'+2",len(Q))

def incidence():
    totals=Counter()
    profile=Counter()
    for s,t in combinations(range(n),2):
        P=paths(s,t)
        common=set(G[s])&set(G[t])
        assert len(common)<=1
        M=[p for p in P if dyad(len(p)-1) and not common.intersection(p)]
        assert M
        # In the even test an adjacent bivalent has only one possible
        # incidence after the edge is removed. At distance two the
        # common neighbor already spends the bivalent budget.
        if not common:
            assert len({p[1] for p in M})>=min(2,len(G[s])-(t in G[s]))
            assert len({p[-2] for p in M})>=min(2,len(G[t])-(s in G[t]))
        if t in G[s]:continue
        L=[p for p in P if dyad(len(p))]
        assert all(any(p[1]!=x for p in L) for x in G[s])
        assert all(any(p[-2]!=x for p in L) for x in G[t])
        def matches(a,b):return a[1]!=b[1] and a[-2]!=b[-2]
        assert any(matches(a,b) for a,b in combinations(L,2))
        at7=any(matches(a,b) and len(a)==len(b)==8 for a,b in combinations(L,2))
        disjoint=any(set(a[1:-1]).isdisjoint(b[1:-1]) for a,b in combinations(L,2))
        both=all(any(p[1]!=x and p[-2]!=y for p in L) for x,y in product(G[s],G[t]))
        totals[len(L)]+=1
        low=(s in T)+(t in T)
        profile[low,at7,disjoint,both]+=1
        assert at7 or low==1
        if s==5 and t==7:
            print("all odd witnesses 5 to 7",L)
            assert not disjoint and not both and at7
            assert not any(p[1]!=13 and p[-2]!=12 for p in L)
    assert totals=={3:20,4:20,5:20,6:25}
    print("all",sum(totals.values()),"nonedges pass, path count histogram",sorted(totals.items()))
    print("all 105 pairs pass even incidence test with stated allowances")
    for k in range(3):
        print("bivalent ends",k,"total, at7, disjoint, both",
              [sum(z for a,z in profile.items() if a[0]==k and (i==0 or a[i])) for i in range(4)])

def menu(s,t):return {len(p)-1 for p in paths(s,t)}
def kind(s,t):return 'S' if (s-t)%5 in [2,3] else 'T'
def sums(a,b,c,d):
    return {len(p)+len(q)-2 for p in paths(a,b) for q in paths(c,d) if set(p).isdisjoint(q)}
def external():
    single={'S':{2,*range(5,14)},'T':set(range(4,15))}
    for a,b in combinations(T,2):assert menu(a,b)==single[kind(a,b)]
    for k,M in single.items():
        excluded=[z for z in range(1,33) if any(dyad(z+c) for c in M)]
        print("single",k,sorted(M),"excluded exterior through 32",excluded)
    double={'TT':{4,*range(6,14)},'SS':set(range(6,13)),'ST':{4,*range(7,14)}}
    exts=Counter()
    for a,b,c,d in permutations(T,4):
        if not (a<b and c<d and a<c):continue
        # Exterior pairing ab,cd. Close by either of the other pairings.
        k=''.join(sorted([kind(a,b),kind(c,d)]))
        actual=sums(a,c,b,d)|sums(a,d,b,c)
        assert actual==double[k]
        exts[k]+=1
    assert exts=={'TT':5,'SS':5,'ST':5}
    for k,M in sorted(double.items()):print("double",k,sorted(M))
    # Over the range of the first few exponents, find the first possible
    # exterior length for a D+1 turn carried by one or by two returns.
    for k,M in single.items():
        feasible=[]
        for z in range(2,128):
            if not any(dyad(z+c) for c in M) and any(dyad(z+c-1) for c in M):
                feasible.append(z)
        print(k,"first surviving D+1 single-return exterior",min(feasible))

def main():
    assert all(connected(G,[i]) for i in range(n))
    H=[set(N) for N in G]+[set(T)]
    for x in T:H[x].add(n)
    assert all(connected(H,S) for S in combinations(range(n+1),2))
    assert any(6 in menu(s,t) for s,t in combinations(T,2))
    print("2-connected, all five bivalents independent, common apex is 3-connected with octagons")
    subset_check()
    cycle_check()
    incidence()
    external()
    print("OK")
if __name__=='__main__':main()
