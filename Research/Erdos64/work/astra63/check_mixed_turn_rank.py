"""Finite additive systems, not physical realizations. No third-party dependencies."""
from collections import defaultdict,Counter
from itertools import combinations


def verify(label, edges, data):
    n=max(max(e) for e in edges)+1
    nbr=[set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and a not in nbr[b]
        nbr[a].add(b)
        nbr[b].add(a)
    assert all(len(N)==3 for N in nbr)
    prices={}
    odd=[]
    metrics=True
    print(label, "edges", edges)
    for v, N in enumerate(nbr):
        Q=data[v]
        odd.append(sum(Q)%2)
        metrics &= 2*max(Q)<=sum(Q)
        assert len(Q)==3 and min(Q)>=2
        for pair,q in zip(combinations(sorted(N),2),Q):
            prices[v,pair]=q
        print(v, tuple(sorted(N)), Q, odd[-1])
    print("minority",min(sum(odd),n-sum(odd)),"nonstrict",metrics)
    zero=set()
    def dfs(path):
        for v in sorted(nbr[path[-1]]):
            if v==path[0] and len(path)>=3 and path[1]<path[-1]:
                yield path
            if v>path[0] and v not in path:
                yield from dfs(path+[v])
    cycles=[]
    for v in range(n):
        for C in dfs([v]):
            l=len(C)
            P=[prices[x,tuple(sorted([C[i-1],C[(i+1)%l]]))] for i,x in enumerate(C)]
            a=sum(P)
            b=2*a-l
            D=1<<(a.bit_length()-1)
            assert D<a and b<2*D
            assert D>=l and 2*(a-D)<=l-1
            S={0}
            for x in P:
                S={s+w for s in S for w in range(x,2*x)}
            assert S==set(range(a,b+1))
            assert all(t&(t-1) for t in S)

            mask=sum(1<<x for x in C)
            cycles.append((mask,a-D,a))
            print("cycle",''.join(map(str,C)),a,b,D)
    P=0
    W=0
    cases=0
    def collect(pos,mask,degree,base):
        nonlocal P,W,cases
        P ^= 1<<degree
        W ^= 1<<base
        cases+=1
        for i in range(pos,len(cycles)):
            C,d,x=cycles[i]
            if not mask&C:
                collect(i+1,mask|C,degree+d,base+x)
    collect(0,0,0,0)
    assert cases==2**(len(edges)-n+1)
    def val(f):
        # Smallest surviving exponent under t=1+u.
        z=0
        while f:
            if f.bit_count()%2:
                return z
            g=0
            while f:
                v=f & -f
                g |= v
                f ^= v|(v<<1)
            z+=1
            f=g
        return "infinite"
    r=len(edges)-n+1
    m=min(sum(odd),n-sum(odd))
    assert P&1 and val(P)>=r-m
    print("cycles",len(cycles),"families",cases,"rank",r,
          "degree",P.bit_length()-1,"order",val(P),"principal order",val(W))
    return m,metrics


prism=[(0,2),(0,3),(0,4),(1,3),(1,4),(1,5),(2,4),(2,5),(3,5)]
a=[(250,2,2),(251,2,249),(7,2,2),(2,2,253),(2,56,4),(2,2,3)]
assert verify("prism",prism,a)[0]>=2


eight=[(0,3),(0,6),(0,7),(1,4),(1,5),(1,6),(2,4),(2,5),(2,7),(3,6),(3,7),(4,5)]
b=[(2,2,3),(3,2,2),(4,2,2),(2,2,4),(5,3,2),(5,3,3),(3,5,2),(3,5,2)]
assert verify("joint",eight,b)[1]



from itertools import combinations_with_replacement
checked = 0
for j in range(3,10):
    for gains in combinations_with_replacement(range(j+1),j):
        # Minimal original width one per summand. A gain of zero is no extra.
        bits=1
        for t in gains:
            bits=bits | (bits<<1) | (bits<<(1+t))
        need=j+sum(t>0 for t in gains)
        mask=(1<<(need+1))-1
        assert bits&mask==mask
        checked+=1
print("bonus lists through nine",checked)
