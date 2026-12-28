"""Independent small arithmetic and skeleton checks for width_without_gaps.md.

Use python -B check_band_descent.py, assertions enabled. No input files.
"""
from itertools import combinations, product
from collections import Counter


def norm(x,D):
    return min(x%D,(-x)%D)


def diameter(xs,D):
    return max((norm(x-y,D) for x,y in combinations(xs,2)),default=0)


def three_tip():
    counts=Counter()
    # Theta half-arms. Normalize the cost from x to i and the
    # final cost at q to zero. All weights can be read modulo D.
    for D in (5,8,17,64):
        for P,Q,p,q,j,A in product(range(-2,3),repeat=6):
            prices=(P+A, Q+q+p+A, Q, P+p+q,
                    j+p+A, j+q+Q+P+A, j+q, j+p+P+Q)
            E=diameter(prices,D)
            assert norm(2*A,D)<=4*E
            counts['theta']+=1
        for x,Y,A in product(range(-6,7),repeat=3):
            # Arc from x to p costs zero, p-q costs x, x-q costs Y.
            prices=(A,x,Y,Y+x+A)
            E=diameter(prices,D)
            assert norm(2*A,D)<=2*E
            counts['cycle']+=1
    return sorted(counts.items())


def components(V,E):
    V=set(V)
    while V:
        v=V.pop()
        seen={v}
        todo=[v]
        for u in todo:
            for a,b in E:
                if a==u and b in V:
                    seen.add(b)
                    V.remove(b)
                    todo.append(b)
                if b==u and a in V:
                    seen.add(a)
                    V.remove(a)
                    todo.append(a)
        yield frozenset(seen)


def connected(V,E):
    return len(list(components(V,E)))==1


def subsets(V):
    for k in range(len(V)+1):
        for A in combinations(sorted(V),k): yield frozenset(A)


def skeletons():
    # Orbit generation by adjacent transpositions, n <= 6.
    for n in range(4,7):
        V=frozenset(range(n))
        seen=set()
        base=set(combinations(V,2))
        swaps=[]
        for i in range(n-1):
            p=list(range(n))
            p[i],p[i+1]=p[i+1],p[i]
            swaps.append({e: tuple(sorted(p[x] for x in e)) for e in base})
        for E in subsets(base):
            if E in seen: continue
            seen.add(E)
            todo=[E]
            for A in todo:
                for perm in swaps:
                    B=frozenset(perm[e] for e in A)
                    if B not in seen:
                        seen.add(B)
                        todo.append(B)
            if all(connected(V-set(c),E) for c in combinations(V,2)):
                yield V,E
        assert len(seen)==1<<len(base)


def routes(E,s,t):
    def grow(u,used,edges):
        if u==t:
            yield frozenset(edges)
            return
        for a,b in E:
            if u not in (a,b): continue
            v=a+b-u
            if v not in used:
                yield from grow(v,used|{v},edges|{(a,b)})
    return list(grow(s,{s},set()))


def modular():
    D=8192
    stats=Counter()
    for V,J in skeletons():
        stats['graphs']+=1
        for x,y in sorted(J):
            E=J-{(x,y)}
            Ps=routes(E,x,y)
            assert Ps
            internal={e for e in E if x not in e and y not in e}
            # Check for proper cuts containing the marker.
            proper=any(sum((u in A)!=(v in A) for u,v in J)==3
                       for A in subsets(V) if x in A and y not in A and
                       2<=len(A)<=len(V)-2)
            for i in range(9):
                S={u for u in V if (19*u+7*i)%11<4}
                P=min(Ps,key=lambda z:(len(z),sorted(z)))
                S-=set().union(*P)
                w={(u,v): (D//2)*((u in S)!=(v in S))+
                   (u*17+v*11+7)%(i+1) for u,v in E}
                costs=[sum(w[e] for e in p) for p in Ps]
                err=diameter(costs,D)
                C=min(costs)
                L=len(V)-1
                bound=2*C+(12*L+2)*err
                assert all(norm(2*w[e],D)<=bound for e in E)
                stats['lumped']+=1
                if not proper:
                    assert all(norm(2*w[e],D)<=6*err for e in internal)
                    stats['interior']+=1
                if bound<D//2:stats['nonvacuous']+=1
    # The matching cut of the prism forces two interior weights
    # of one even with zero tolerance, so the hypothesis matters.
    E={(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(1,4),(2,5)}
    assert {len(P&{(1,4),(2,5)}) for P in routes(E,0,3)}=={1}
    assert norm(2,D)>0
    return sorted(stats.items())


def hybrid():
    stats=Counter()
    for V,J in skeletons():
        for s,t in sorted(J):
            if any(sum(v in e for e in J)!=3 for v in (s,t)): continue
            G=J-{(s,t)}
            Ps=routes(G,s,t)
            for F in subsets(G):
                if not F:continue
                H=G-F
                eligible=[p for p in Ps if p<=H]
                if not eligible:continue
                stats['link choices']+=1
                blocks=[]
                for K in sorted(subsets(V),key=len,reverse=True):
                    if len(K)<3 or any(K<=A for A in blocks):continue
                    if all(connected(K-{u},H) for u in K):
                        blocks.append(K)
                partner={e:[f for f in H if not connected(V,G-{e,f})] for e in F}
                assert all(len(fs)<=1 for fs in partner.values())
                stats['exceptional']+=sum(map(len,partner.values()))
                for K in blocks:
                    E={e for e in H if set(e)<=K}
                    exits=set()
                    for R in components(V,H-E):
                        if K&R and any(set(f)&R for f in F):
                            assert len(K&R)==1
                            exits.update(K&R)
                    assert len(exits)>=2
                    if len(exits)!=2:continue
                    stats['two exits']+=1
                    assert (K-exits)&{s,t}
                    assert E<=set().union(*eligible)
                    if {s,t}<=(K-exits):
                        stats['both markers']+=1
                        assert not any(partner.values())
                    if len(F)==1:
                        stats['single link']+=1
    # K4 with two removed s edges. The light triangle misses
    # all s,t routes. This explains the light-connectivity test.
    H={(1,2),(1,3),(2,3)}
    assert not routes(H,0,1)
    assert all(connected({1,2,3}-{u},H) for u in (1,2,3))
    return sorted(stats.items())


def descent():
    stats=Counter()
    # Exterior [128,247] from [118,237] plus ten bare units.
    # Cheap prices 1..8. The next band allows 129..264.
    def band(x):
        lo,hi=128+x,247+x
        D=1<<((lo-1).bit_length()-1)
        return D if hi<2*D else 0
    assert [x for x in range(1,265) if band(x)]==list(range(1,9))+list(range(129,265))
    items=[(1,), (1,2,3), (1,2,3,4), (2,3,4,5),
           (1,2,3,129), (1,2,3,132), (1,2,3,257), (2,3,4,5,130)]
    for j in range(1,5):
        for menus in product(items,repeat=j):
            for B in range(4):
                minimum=B+sum(m[0] for m in menus)
                if band(minimum)!=128:continue
                totals={B+sum(seq) for seq in product(*menus)}
                if not all(map(band,totals)):continue
                stats['valid sums']+=1
                if band(max(totals))!=128:
                    stats['single escapes']+=1
                    assert any(band(minimum+m[-1]-m[0])>128 for m in menus)
                else:assert max(totals)<=8
    # Independent sum of menus and a union of two routes must not
    # be confused. These are arithmetic data, not a physical body.
    options=[(1,2,3),(1,2,3,4)]
    cheap={1+sum(p) for p in product(*options)}
    high={1+sum(p) for p in product(range(65,132),repeat=2)}
    assert cheap==set(range(3,9)) and high==set(range(131,264))
    assert {band(x) for x in cheap}=={128}
    assert {band(x) for x in high}=={256}
    # Local translated intervals, including jumps at individual slots.
    entries=[(1,1,1),(1,1,3),(2,2,5),(1,4,9),(1,65,131),
             (65,65,131),(61,65,131),(64,64,129)]
    for n in range(1,5):
        for slots in product(entries,repeat=n):
            A,B=128+1,247+1
            for d,l,u in slots:
                assert A+l<=B+d+1
                A+=d
                B+=u
            D=1<<((A-1).bit_length()-1)
            if B>=2*D:continue
            stats['avoiding routes']+=1
            assert D>=128 and D%128==0
            assert 0<2*(A-D)<9+1+n
            assert all(u-2*d<9+1+n for d,l,u in slots)
    for M in (3,4,5,19,128,1<<40):
        L=M*M
        P0=32*M**9
        # Scale by 10^5 L^3 to avoid rational arithmetic.
        W=10**8*L**4*P0+1
        U=10**5*L**3
        assert W>1000*L*P0*U
        assert 36*L+12<=50*L
        assert U>3*50*L
        assert U>25*L*L+3
        assert U>3*100*56*L*L
        assert W>100*M*P0*U
    return sorted(stats.items())


if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    print('three tips',three_tip(),flush=True)
    print('modular',modular(),flush=True)
    print('hybrid',hybrid(),flush=True)
    print('descent',descent(),flush=True)
