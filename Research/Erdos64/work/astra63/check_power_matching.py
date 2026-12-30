"""Small path controls for power_matching.md, separate from its proof."""
from math import gcd
from itertools import combinations, product


def matchings(S):
    if not S:
        yield ()
        return
    a=S[0]
    for i in range(1,len(S)):
        for m in matchings(S[1:i]+S[i+1:]):
            yield ((a,S[i]),)+m


def cross(a,b):
    x,y=a[:2]
    u,v=b[:2]
    return x<u<y<v or u<x<v<y


def money(n,E,L):
    adj=[[] for _ in range(n)]
    for h,(i,j,w) in enumerate([(i,i+1,L) for i in range(n-1)]+list(E)):
        adj[i].append((j,w,h))
        adj[j].append((i,w,h))
    prices=set()
    for start in range(n-1):
        stack=[(start,1<<start,0,-1)]
        while stack:
            x,seen,d,prev=stack.pop()
            if start==0 and x==n-1:
                prices.add((n-1)*L-d)
            for y,w,h in adj[x]:
                if y==start and h!=prev:
                    if (d+w)&(d+w-1)==0:
                        return None
                elif y>start and not (seen>>y&1):
                    stack.append((y,seen|1<<y,d+w,h))
    if not prices or min(prices)<0:
        return None
    return prices


def check(n,L):
    tries=ok=ties=0
    ratio=0
    for m in matchings(tuple(range(n))):
        if L==1 and any(y==x+1 for x,y in m):
            continue
        for p in product(*[[1<<i for i in range(5) if 1<<i<(y-x)*L]
                            for x,y in m]):
            tries+=1
            E=[(x,y,v) for (x,y),v in zip(m,p)]
            K=money(n,E,L)
            if K is None:
                continue
            ok+=1
            E=[(L*x,L*y,w) for x,y,w in E]
            g=gcd(*K)
            g0=g//gcd(2,g)
            ratio=max(ratio,len(m)*g/max(K))
            assert all(g<1 or (y-x-v)%g==0 for x,y,v in E)
            for e,f,h in combinations(E,3):
                if cross(e,f) and cross(e,h) and cross(f,h):
                    ties+=1
                    assert f[2]%g0==0
                    assert 2*f[2]<(e[1]-e[0]-e[2])+(h[1]-h[0]-h[2])
            good=[e for e in E if e[2]%g0==0]
            G=set(good)
            keep=[]
            while G:
                C=[G.pop()]
                for e in C:
                    for f in list(G):
                        if cross(e,f):
                            C.append(f)
                            G.remove(f)
                tips=sorted(x for e in C for x in e[:2])
                keep+=tips[1:-1]
            assert all(abs(i-j)>=g0 for i,j in combinations(keep,2))
            for mask in range(1<<len(E)):
                C=[e for i,e in enumerate(E) if mask>>i&1]
                if not any(cross(e,f) for e,f in combinations(C,2)):
                    assert len(K)>len(C)
    print('tips',n,'gap',L,'matchings with prices',tries,'valid',ok,
          'crossing triples',ties,'largest n*g/M',round(ratio,5))


def chain(t):
    # Ordered positions as in the nested-return switch in tripod_normalization.
    n=2*t+4
    span=[(2*i-1,2*i+2) for i in range(1,t+1)]
    span.extend([(2,2*t+4),(2*t+1,2*t+3)])
    edges=span+[(j,j+1) for j in range(2,n,2)]
    nbr={v:[] for v in range(1,n+1)}
    for x,y in edges:
        nbr[x].append(y)
        nbr[y].append(x)
    path=[1]
    while path[-1]!=n:
        z=[x for x in nbr[path[-1]] if x not in path]
        assert len(z)==1
        path.append(z[0])
    assert len(path)==n
    # Test every unit gap basis separately, so the omitted-length identity
    # also holds for arbitrary sums of different gap lengths.
    for k in range(1,n):
        count=sum(x<=k<y for x,y in span)-int(k%2==1)
        assert count==2*int(2<=k<2*t+3)


if __name__=='__main__':
    for n in (4,6,8):
        for L in (1,3,9,35):
            check(n,L)
    for t in range(1,160):
        chain(t)
    print('verified helper-chain lengths',159)
