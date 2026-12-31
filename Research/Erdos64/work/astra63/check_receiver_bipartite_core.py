"""Finite tests of ordered parity, auxiliary contacts and neighborhood charges.

They do not verify the assumed graph theorems or the asymptotic conclusions.
Only the standard library is needed.
"""
from itertools import combinations
from random import Random
from math import gcd


def edge(a,b):
    return min(a,b),max(a,b)


def path_edges(p):
    return {edge(a,b) for a,b in zip(p,p[1:])}


def simple(P):
    return len(P)==len(set(P))


def path(a,b):
    step=1 if a<=b else -1
    return list(range(a,b+step,step))


def orientation():
    tests=inversions=0
    for n in range(5,19):
        for a,b in combinations(range(n),2):
            for x in range(a+1,n):
                R=path(0,a)+path(b,x)
                assert simple(R)
                for p in range(1,7):
                    for u in range(1,5):
                        price=a+p+abs(b-x)+u
                        assert (price-(x+u))%2==(p-(b-a))%2
                        assert price-p-u<=n-1
                        tests+=1
        for a,x in combinations(range(n),2):
            for q,y in combinations(range(n),2):
                # Rungs a-y and x-q, rails disjoint by offset n.
                first=path(0,a)+path(n+y,2*n-1)
                second=path(n,n+q)+path(x,n-1)
                assert set(first).isdisjoint(second)
                for p in (1,4):
                    for u in (3,6):
                        total=len(first)+len(second)-4+p+u
                        assert total-(a+p)==(n-1-y)+q+n-1-x+u
                        assert total-(u-x)==a+p+(n-1-y)+q+n-1
                inversions+=1
    print("P parity bypasses",tests,"Q inversion pairs",inversions)


def connected(V,E):
    V=set(V)
    if not V:
        return True
    stack=[min(V)]
    seen=set(stack)
    while stack:
        a=stack.pop()
        for v in V-seen:
            if edge(a,v) in E:
                seen.add(v)
                stack.append(v)
    return V==seen


def two_connected(V,E):
    return len(V)>=3 and connected(V,E) and all(connected(V-{u},E) for u in V)


def bipartite(V,E):
    color={}
    for a in V:
        if a in color:
            continue
        color[a]=0
        stack=[a]
        while stack:
            w=stack.pop()
            for v in V:
                if edge(w,v) not in E:
                    continue
                if v in color:
                    if color[v]==color[w]:
                        return False
                else:
                    color[v]=color[w]^1
                    stack.append(v)
    return True


def allpaths(V,E,x,y):
    stack=[(x,)]
    while stack:
        p=stack.pop()
        if p[-1]==y:
            yield p
        else:
            for z in V-set(p):
                if edge(z,p[-1]) in E:
                    stack.append(p+(z,))


def terminal_states():
    count=coverage=coherent=0
    for n in range(1,5):
        W=set(range(n))
        x=n
        q=n+1
        V=W|{x,q}
        candidate=list(combinations(range(n+2),2))
        for mask in range(1<<len(candidate)):
            E={e for j,e in enumerate(candidate) if mask>>j&1}
            if (x,q) not in E or not connected(W,E):
                continue
            if any(not any(edge(t,w) in E for w in W) for t in (x,q)):
                continue
            if not all(connected(V-{w},E) for w in W):
                continue
            count+=1
            assert two_connected(V,E)
            uses=set()
            parity={}
            for p in allpaths(V,E,x,q):
                if len(p)==2:
                    continue
                uses.update(path_edges(p))
                parity.setdefault(p[-2],set()).add((len(p)-1)%2)
            assert uses==E-{(x,q)}
            coverage+=len(uses)
            if all(len(t)==1 for t in parity.values()):
                assert bipartite(W|{x},E)
                coherent+=1
    print("augmented contact graphs",count,"covered edges",coverage,
          "terminal-parity coherent",coherent)


def metrics(rng):
    normal=cross=0
    for _ in range(20000):
        R=rng.randint(1,100)
        g=rng.randint(2*R+1,60*R+1)
        h=g//gcd(g,2)
        x,y,z=sorted(rng.sample(range(0,5000),3))
        p=rng.randint(1,R)
        t=y+p+g*rng.randint(1,5)
        # Two crossing tests would align y,z with the same far tip.
        assert not (y%h==z%h==t%h)
        if g>32*R:
            y=x+rng.randint(5*R,7*R)
        s=rng.randint(1,10)
        u=x+rng.randint(1,R)+g*s
        v=y+rng.randint(1,R)+g*s
        if y-x>=5*R and abs(v-u)<g/4 and y-x<g/4:
            assert x<y<u<v
            cross+=1
        normal+=1
    print("large-divisor local tests",normal,"fixed-bin increasing pairs",cross)


def neighborhood(rng):
    tests=hits=0
    for _ in range(2000):
        m=rng.randrange(20,200)
        R=rng.randint(1,10)
        # Abstract weighted local moves between path positions.
        moves={}
        for i in range(m):
            moves.setdefault(i,[]).append((i+1,1))
            moves.setdefault(i+1,[]).append((i,1))
        bad=set()
        for _ in range(8):
            i,j=sorted(rng.sample(range(m+1),2))
            q=rng.randint(1,j-i)
            moves[i].append((j,q))
            moves[j].append((i,q))
            if q<=R and q!=j-i:
                bad.update((i,j))
        for i in range(m+1):
            if any(abs(i-x)<=R for x in bad):
                continue
            dist={i:0}
            stack=[i]
            while stack:
                u=stack.pop()
                for v,a in moves[u]:
                    if dist[u]+a<=R and dist[u]+a<dist.get(v,R+1):
                        dist[v]=dist[u]+a
                        stack.append(v)
            assert all(abs(v-i)<=d for v,d in dist.items())
            tests+=1
        B={}
        for i in sorted(rng.sample(range(m),min(m,15))):
            d,p=rng.randint(0,R),rng.randint(1,2*R)
            B[i]=(d,p)
        Q={i+d+j for i,(d,p) in B.items() for j in range(1,p+1,2)}
        zone={x for i in B for x in range(i-R,i+R+1)}
        assert len(zone)<=20*(R+1)*len(Q)
        hits+=1
    print("short-return local distances",tests,
          "interval-cover examples",hits)


if __name__=="__main__":
    r=Random(641232)
    orientation()
    terminal_states()
    metrics(r)
    neighborhood(r)
