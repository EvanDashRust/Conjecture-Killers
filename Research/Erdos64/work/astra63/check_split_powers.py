"""Six pair masks, ordinary star and simultaneous double join tests.
Run python -B check_split_powers.py. No external packages or old scripts."""
from itertools import combinations, permutations, product
from collections import Counter


pairs=tuple(combinations(range(4),2))
splits=((0,5),(1,4),(2,3))
triangles=[]
for omit in range(4):
    for b in product((0,1),repeat=3):
        fees=list(b)
        fees.insert(omit,None)
        triangles.append(tuple((j,fees[x]+fees[y])
                        for j,(x,y) in enumerate(pairs) if omit not in (x,y)))


def star_tests(W):
    return all(any((W[j]>>k)&1 for j,k in c) for c in triangles)


def forced(W,k):
    """Which inactive splits force some *different* matching at this shift?"""
    A=set()
    for m,(p,q) in enumerate(splits):
        for t,u in product(range(3),repeat=2):
            if t+u==k and not ((W[p]>>t)&1 or (W[q]>>u)&1):
                A.add(m)
    return A


def complement(W):
    return tuple(7-int(f'{x:03b}'[::-1],2) for x in W)


def possible(W):
    V=complement(W)
    choices=[]
    for k in (1,2,3):
        a,b=forced(W,k),forced(V,4-k)
        if a and b and len(a|b)==3:
            return False
        choices.append((a,b))
    return choices


def mask_scan():
    valid=[]
    count=0
    for W in product(range(8),repeat=6):
        if not star_tests(W) or not star_tests(complement(W)):
            continue
        count+=1
        if possible(W):
            valid.append(W)
    paths=set()
    for u in permutations(range(4)):
        E={tuple(sorted(p)) for p in zip(u,u[1:])}
        paths.add(tuple(7*int(e in E) for e in pairs))
    assert count==486 and len(valid)==12 and set(valid)==paths
    for W in valid:
        J=possible(W)
        assert J[0]==J[1]==J[2]
        a,b=J[0]
        assert len(a)==len(b)==1 and a!=b
    assert possible((0,0,7,7,0,7))==[({1},{2})]*3
    print('Allocations',8**6,'simultaneous triple tests passed',count,
          'disjoint survivors',len(valid),'all complementary paths')
    print('Representatives: 03,12,23 versus 01,02,13. Common forced matching 01|23.')


def models():
    for links in (
        [(2,7),(3,1),(11,13),(4,8),(9,0)],
        [(3,7),(12,10),(4,2),(8,6),(13,1)]
    ):
        G=[{(i-1)%14,(i+1)%14} for i in range(14)]
        for x,y in links:
            G[x].add(y)
            G[y].add(x)
        yield G


def path(G,r,t,U):
    if r==t:
        yield U
        return
    for x in G[r]-U:
        yield from path(G,x,t,U|{x})


def power(p):
    return p>0 and not p&(p-1)


def dictionaries(G):
    for x,A in enumerate(G):
        for y in A:
            assert not any(len(W) in (4,8) for W in path(G,x,y,{x}))
    ports=[i for i,A in enumerate(G) if len(A)==2]
    assert len(ports)==4 and all(2<=len(A)<=3 for A in G)
    routes=[list(path(G,ports[x],ports[y],{ports[x]})) for x,y in pairs]
    L=[{len(P)-1 for P in Z} for Z in routes]
    S=tuple(sum(1<<t for t in range(3) if any(power(x+t) for x in Z)) for Z in L)
    assert star_tests(S)
    M=[{len(P)+len(Q)-2 for P in routes[p] for Q in routes[q] if not P&Q}
       for p,q in splits]
    for u in range(4):
        for R in forced(S,u):
            assert any(power(a+u) for i,Z in enumerate(M) if i!=R for a in Z)
    for J in combinations(M,2):
        assert {x%2 for A in J for x in A}=={0,1}
    return ports,L,M


def transfers():
    count=hits=0
    summary=Counter()
    for G,H in product(models(),repeat=2):
        p,L,T=dictionaries(G)
        for perm in permutations(range(4)):
            # A physical relabeling of the second shore's cut edges.
            q,R0,M0=dictionaries(H)
            q=[q[i] for i in perm]
            routes=[list(path(H,q[x],q[y],{q[x]})) for x,y in pairs]
            R=[{len(P)-1 for P in Z} for Z in routes]
            M=[{len(P)+len(Q)-2 for P in routes[i] for Q in routes[j] if not P&Q}
               for i,j in splits]
            single={(a+t,b+2-t) for i in range(6) for a in L[i] for b in R[i]
                    for t in range(3) if power(a+t) and power(b+2-t)}
            double={(a+t,b+4-t) for i in range(3) for j in range(3) if i!=j
                    for a in T[i] for b in M[j] for t in range(1,4)
                    if power(a+t) and power(b+4-t)}
            assert single or double
            for a,b in single|double:
                assert power(a+b)==(a==b)
            count+=1
            hits+=any(a==b for a,b in single|double)
            summary[bool(single),bool(double)]+=1
    print('Literal 14-site shore pair controls',count,'dyadic hits',hits,
          'by single,double triggers',sorted(summary.items()))


if __name__=='__main__':
    assert __debug__
    mask_scan()
    transfers()
    print('PASS. Crossing assemblies may have dyadics.')
