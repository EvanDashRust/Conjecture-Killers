"""Exact finite checks for profile_decision.md and class_switch.md."""
from collections import Counter,defaultdict
from itertools import combinations,product
from fractions import Fraction

stats=Counter()

def spans(gens):
    U={0}
    for x in gens:
        U|={x^y for y in U}
    return frozenset(U)

def subspaces(V):
    seen={frozenset([0])}
    q=list(seen)
    for H in q:
        for x in V-H:
            L=H|{x^u for u in H}
            if L not in seen:
                q.append(L)
                seen.add(L)
    return q

def bits(m):
    return [i for i in range(m.bit_length()) if m>>i&1]

def components(vertices,edges):
    result=[]
    while vertices:
        W={min(vertices)}
        while True:
            Z=W.copy()
            for e in edges:
                if set(e)&W:
                    Z.update(e)
            if Z==W:
                break
            W=Z
        result.append(W)
        vertices=vertices-W
    return result

def edgescope(E,U):
    return {x for i in U for x in E[i]}

def graph_cycles(E):
    V=set()
    for x in range(1<<len(E)):
        b=Counter(v for i in bits(x) for v in E[i])
        if all(not a%2 for a in b.values()):
            V.add(x)
    return frozenset(V)

def minimal(V):
    return {x for x in V if x and not any(y and y!=x and y&x==y for y in V)}

def check(E):
    V=graph_cycles(E)
    circuits=minimal(V)
    for H in subspaces(V):
        if len(H)==1:
            continue
        scales=sorted(H)
        tests=defaultdict(list)
        for i in range(len(E)):
            t=tuple(u>>i&1 for u in scales)
            if any(t):
                tests[t].append(i)
        F=list(tests)
        U=[i for z in F for i in tests[z]]
        small=minimal(H)
        if not small<=circuits:
            continue
        groups={i:j for j,z in enumerate(F) for i in tests[z]}
        supp=[frozenset(groups[i] for i in bits(x)) for x in small]
        if not all(any(a in S and b in S for S in supp)
                   for a,b in combinations(range(len(F)),2)):
            continue
        stats['admissible_supports']+=1
        if len(F)==1:
            continue
        in_U=edgescope(E,U)
        oldclasses=defaultdict(set)
        for i in U:
            s=frozenset(x for x in circuits if not set(bits(x))-set(U) and x>>i&1)
            oldclasses[s].add(i)
        for f,z in enumerate(F):
            P=set(tests[z])
            edges=[E[i] for i in U if i not in P]
            parts=components(in_U,edges)
            parts=[Q for Q in parts if len(Q)>1]
            # Connectivity of the surviving coordinate support matroid
            pairs=[pair for S in supp if f not in S for pair in combinations(S,2)]
            b=components(set(range(len(F)))-{f},pairs)
            assert len(b)==len(parts)
            assert all(sum(x in E[i] for i in P)==2 for x in
                       in_U-set.union(*parts))
            d=len(parts)
            m=len(P)-len(in_U-set.union(*parts))
            assert m>=d
            k=sum(C<=P for C in oldclasses.values())
            assert (k==1)==(d==m)
            qdeg=[sum(x in Q for i in P for x in E[i]) for Q in parts]
            assert sum(qdeg)==2*m
            stats['coordinate_deletions']+=1
            if k>1:
                stats['strict_mergers']+=1
            if max(qdeg)<=4:
                # Necessary cactus test is conditional on a graph realization
                # of the distinct-coordinate code. Test the count directly.
                if k>m-d+1:
                    stats['tester_rejections']+=1
                else:
                    stats['low_contact_counts']+=1

def linear(A,b):
    a=[list(map(Fraction,row))+[Fraction(v)] for row,v in zip(A,b)]
    k=0
    for i in range(len(A[0])):
        for j in range(k,len(a)):
            if a[j][i]:
                a[k],a[j]=a[j],a[k]
                break
        else:
            return False
        v=a[k][i]
        a[k]=[x/v for x in a[k]]
        for j in range(len(a)):
            if j!=k and a[j][i]:
                a[j]=[p-a[j][i]*q for p,q in zip(a[j],a[k])]
        k+=1
    return all(not row[-1] for row in a[k:])

def parity(E):
    V=graph_cycles(E)
    cs=sorted(minimal(V))
    assert all(any(x>>i&1 and x>>j&1 for x in cs)
               for i,j in combinations(range(len(E)),2))
    tests={tuple(x>>i&1 for x in cs) for i in range(len(E))}
    A=list(zip(*tests))
    L=set()
    zero=(0,)*len(cs)
    L.add(zero)
    for col in tests:
        L.update([tuple(a^b for a,b in zip(col,w)) for w in L])
    for f in L-{zero}:
        assert linear(A,f)==(f in tests)
        stats['parity_tests']+=1
        stats['omitted_parities']+=int(f not in tests)

caps=[list(combinations(range(4),2)),list(product(range(3),range(3,6))),
      [(i,i^k) for i in range(8) for k in (1,2,4) if i<(i^k)]]
for E in caps:
    check(E)
    parity(E)
# Three cyclic blocks remaining after deletion of one edge
parity([(i,i+1) for i in range(3) for _ in range(2)]+[(0,3)])
parity([(0,1)]*5)

def matchings(S):
    if not S:
        yield ()
        return
    u=min(S)
    for v in sorted(S-{u}):
        for P in matchings(S-{u,v}):
            yield ((u,v),)+P

def chord_trial(k,P):
    # A cyclic word has two visits per vertex. Each step is an edge
    # with the departure half numbered 2i and arrival half numbered 2i+1.
    n=2*k
    base=[(2*i,2*i+1) for i in range(n)]
    def cycle(flips):
        E=base.copy()
        for x,(i,j) in enumerate(P):
            a,b=(2*i-1)%(2*n),2*i
            c,d=(2*j-1)%(2*n),2*j
            E.extend(((a,c),(b,d)) if x in flips else ((a,b),(c,d)))
        return len(components(set(range(2*n)),E))==1
    assert cycle(set())
    for x in range(k):
        assert cycle({x})
    for x,y in combinations(range(k),2):
        (i,j),(p,q)=P[x],P[y]
        assert cycle({x,y})==((i<p<j)==(i<q<j))
        stats['double_switches']+=1
    ok=not any((i<p<j)!=(i<q<j) for (i,j),(p,q) in combinations(P,2))
    if ok:
        assert all(cycle(set(bits(mask))) for mask in range(1<<k))
        stats['noncrossing_diagrams']+=1

for k in range(1,6):
    for P in matchings(set(range(2*k))):
        chord_trial(k,P)
S=set(range(6))
factors=[((5,i),((i+1)%5,(i-1)%5),((i+2)%5,(i-2)%5)) for i in range(5)]
for a,b in combinations(factors,2):
    assert len(components(S,a+b))==1
    stats['six_contact_pairs']+=1

for k,n in sorted(stats.items()):
    print(k,n)
