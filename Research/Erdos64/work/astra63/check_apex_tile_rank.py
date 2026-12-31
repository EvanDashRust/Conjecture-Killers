"""Arithmetic and prefix controls only. Run with assertions enabled."""
from itertools import combinations
from collections import Counter
from random import Random

assert __debug__
rand = Random(681)

def paths(G, s, t, allowed):
    path=[s]
    def go(x):
        if x==t:
            yield tuple(path)
        else:
            for y in G[x]:
                if y in allowed and y not in path:
                    path.append(y)
                    yield from go(y)
                    path.pop()
    yield from go(s)

def components(G,nodes):
    rem=set(nodes)
    while rem:
        w=rem.pop()
        W={w};pending=[w]
        while pending:
            x=pending.pop()
            for u in G[x]:
                if u in rem:
                    W.add(u); pending.append(u); rem.remove(u)
        yield W

graphcount=inner=prefix=0
for n in range(3,9):
    vertices=set(range(n)); edges=list(combinations(vertices,2))
    for b in range((1<<len(edges)) if n<=5 else 300):
        mask=b if n<=5 else rand.randrange(1<<len(edges))
        G=[set() for _ in vertices]
        for i,(u,v) in enumerate(edges):
            if mask&(1<<i):
                G[u].add(v); G[v].add(u)
        roads=list(paths(G,0,1,vertices))
        if not roads:
            continue
        graphcount+=1
        full={len(p)-1 for p in roads}
        m=max(full)
        p=max(roads,key=len)
        for W in components(G,vertices-set(p)):
            tips=sorted((i,v) for i,v in enumerate(p) if G[v]&W)
            for (i,a),(j,b) in combinations(tips,2):
                for route in paths(G,a,b,W|{b}):
                    if len(route)<4 or route[1] not in W:
                        continue
                    u,v=route[1],route[-2]
                    choices=list(paths(G,u,v,W))
                    costs={len(t)-1 for t in choices}
                    assert {t+2+m-(j-i) for t in costs}<=full
                    inner+=1

        # Prefix shortening at a station in the through core.
        H=[set() for _ in vertices]
        for path in roads:
            for u,v in zip(path,path[1:]):
                H[u].add(v); H[v].add(u)
        for P in rand.sample(roads,min(2,len(roads))):
            for W in components(H,set().union(*map(set,roads))-set(P)):
                tips=sorted(set(P)&set().union(*(H[x] for x in W)))
                assert len(tips)>=2
                for t in tips:
                    R=H.copy()+[set()]
                    R=[s.copy()&W for s in R]
                    for v in W:
                        if v in H[t]:
                            R[v].add(t)
                        if (set(tips)-{t})&H[v]:
                            R[v].add(n);R[n].add(v)
                    assert all(len(r)<=m+1 for r in paths(R,t,n,W|{n}))
                    for u in W:
                        pre={len(r)-1 for r in paths(H,t,u,W)}
                        assert pre
                        for g in range(1,6):
                            assert {a%g for a in pre}=={a%g for a in pre if a<=4*g*m}
                        prefix+=1
print("graphs",graphcount,"proper off-path substitutions",inner,"one-contact prefix checks",prefix)

# Power order margins at exponent 8/5 under the two log allowances.
def ilog(x):
    return x.bit_length()-1
orders=0
for j in range(20,70):
    d=1<<(25*j)
    for a in range(0,11*j+1,j):
        n=d<<a
        h=1<<(20*j-5*a//3)
        H=1<<(a+j)
        J=1<<((5*a+7*j)//3)
        assert H*d>n
        assert (J**3)>H**5*ilog(n)**3
        assert (h+1)*J*ilog(n)<d
        assert (1+h)**3*n**5*ilog(n)**6<d**8
        orders+=1
print("scale separations",orders)
counts=0
for j in range(2,45):
    b=1<<(6*j)
    for a in range(3*j,4*j+1):
        k=1<<(a-2*j)
        T=b//k
        t=T//(k+ilog(b))
        if t>0:
            assert k*k*(k+ilog(b))*b*t*T<=b**3
            assert k*k*(k+ilog(b))*b*(t+1)*T>b**3
            counts+=1
print("nested second-level cutoff identities",counts)


# Dyadic charging over distinct assigned feet and exponent 5/3.
a=bnd=0
for j in range(8,110):
    H=1<<(2*j)
    N=H**2
    # eps slack in the number of tiles. Simple scaling exercises.
    u=(1<<j)*(j**3)
    menus_per_length=1<<j
    assert u*u > menus_per_length**2*H.bit_length()
    for bpow in range(2*j-1,4*j+1):
        B=1<<bpow
        if B>=H:
            assert B**3*N >= B*B*H**3
        # use exactly the squared version of the normalized claim
        assert 2*B**3*H >= B*B*N
        a+=1
        v=H*B
        k=H
        T=v//k
        for D in (T,T<<j,T**5,T**6):
            r4= v**4*T//D
            assert r4*D**2>=v**4*T**2
            if D>=T**5:
                assert r4*D**4>=v**4*T**16
            bnd+=1
print("long-component charge and scale checks",a,bnd)
print("OK; no verification of the cited all-order hypotheses")
