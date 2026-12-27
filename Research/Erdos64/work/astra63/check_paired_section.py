"""Physical controls for the two-flow application. All weighted edges can
be independently subdivided. This tests routing and incidence rules only.
"""
from itertools import combinations, product
from random import Random
from collections import Counter

assert __debug__

def connected(G,sites):
    V=set(sites)
    if not V:return True
    Q=[next(iter(V))]
    S=set(Q)
    for x in Q:
        for y in G[x]&V:
            if y not in S:S.add(y);Q.append(y)
    return S==V

def classify():
    # Original 3-connectivity implies that every nonempty subset of
    # the component has at least three different outside neighbors.
    cases=Counter()
    for n in range(1,6):
        U=set(range(n));X=n;Y=n+1;Z=n+2
        E=list(combinations(U,2))
        for bits in range(1<<len(E)):
            G=[set() for _ in range(n+3)]
            for j,(a,b) in enumerate(E):
                if bits>>j&1:G[a].add(b);G[b].add(a)
            if not connected(G,U):continue
            for k in [1,2]:
                for C in combinations(U,k):
                    for v,w in product(U,repeat=2):
                        H=[a.copy() for a in G]
                        for j,e in [*((j,X) for j in C),(v,Y),(w,Z)]:
                            H[j].add(e);H[e].add(j)
                        if any(len(H[u])<3 for u in U):continue
                        if any(len(set().union(*(H[i] for i in V))-set(V))<3
                               for j in range(2,n+1) for V in combinations(U,j)):continue
                        cases[n,k]+=1
                        if n==1:
                            assert k==1 and C[0]==v==w
                            continue
                        W=U if k==1 else U|{X}
                        u=C[0] if k==1 else X
                        assert len(W)>=3 and len({u,v,w})==3
                        assert all(connected(H,W-{s}) for s in W)
    print("three-contact classifications by order and entry count",sorted(cases.items()))

def direct_tests():
    rng=Random(628104)
    hits=Counter()
    for kind,root in product(["common","one","two"],["on","left","right"]):
        for rep in range(25):
            A=list(range(17));J=list(range(20,29))
            weights={}
            def edge(x,y,w=None):
                assert x!=y
                k=tuple(sorted((x,y)))
                if not k in weights:weights[k]=w if w is not None else rng.randint(1,9)
                return weights[k]
            def add(P):
                for a,b in zip(P,P[1:]):edge(a,b)
                return P
            def length(P):
                assert len(set(P))==len(P)
                return sum(weights[tuple(sorted((x,y)))] for x,y in zip(P,P[1:]))
            def cost(pair):
                a,b=pair
                assert set(a).isdisjoint(b)
                assert {a[0],b[0]}=={A[0],J[0]} and {a[-1],b[-1]}=={A[-1],J[-1]}
                return length(a)+length(b)
            add(A);add(J)
            o=cost((A,J))
            # A parallel return with exactly the old rail price. Test a
            # branch at either contact, also in the direct-on-A case.
            C=[A[6],40,41,42,A[10]]
            for k,(a,b) in enumerate(zip(C,C[1:])):
                edge(a,b,edge(A[6+k],A[7+k]))
            assert length(C)==length(A[6:11])
            if root=="on":i=6;pref=[A[i]]
            elif root=="left":i=6;pref=C[:3]
            else:i=10;pref=C[-1:1:-1]
            x=pref[-1]
            u=x if kind=="two" else 50
            if x!=u:pref=add(pref+[u])
            if kind=="common":v=w=u
            else:
                v,w=51,52
                add([u,v,w,u])
            lo=add([v,53,J[3]]);hi=add([w,54,J[5]])
            h=add([A[2],60,J[7]]);k2=add([A[14],61,J[1]])
            def splice(X,Y):
                assert X[-1]==Y[0]
                return X+Y[1:]
            def change(P,Q):
                a,b=A.index(P[0]),A.index(Q[0])
                c,d=J.index(P[-1]),J.index(Q[-1])
                assert a<b and d<c
                fst=A[:a]+P+J[c+1:]
                snd=J[:d]+Q[::-1]+A[b+1:]
                return cost((fst,snd))-o
            def ca(j):return length(A[:j+1])
            def cj(j):return length(J[:j+1])
            fixed=length(k2)-length(h)-ca(14)-ca(2)+cj(1)+cj(7)
            for first in [0,1]:
                if kind=="common":base=other=pref
                else:
                    base=pref+[v if not first else w]
                    other=base+[w if not first else v]
                low=splice(base if not first else other,lo)
                high=splice(other if not first else base,hi)
                suffix=[v] if v==w else [v,w]
                detour=splice(splice(lo[::-1],suffix),hi)
                assert set(detour).isdisjoint(A)
                jroute=J[:3]+detour+J[6:]
                diff=cost((A,jroute))-o
                G=change(high,k2)-change(h,low)
                if not first:
                    assert G-diff==fixed+2*(ca(i)-cj(3)-length(lo))
                else:
                    assert G+diff==fixed+2*(ca(i)-cj(5)+length(hi))
                hits[kind,root]+=1
    print("through-pair and J-only substitutions",sum(hits.values()),"cases",len(hits))

if __name__=='__main__':
    classify()
    direct_tests()
    print("OK")
