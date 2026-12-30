"""Finite replay of the last-rung and signed-scale constructions. Python 3.10+."""
from itertools import permutations
from math import gcd
from random import Random

rng = Random(640036)


def walks(adj, start, finish):
    def dfs(v, used, cost):
        if v == finish:
            yield used, cost
            return
        for w, price in adj[v]:
            if w not in used:
                yield from dfs(w, used + (w,), cost + price)
    yield from dfs(start, (start,), 0)


def last_return(n, perm, p):
    # Prices are integral edge weights on private paths. Enumerate the full
    # underlying small routing problem independently of the shorter prefix.
    a = [[] for _ in range(2*n)]

    def edge(x,y,c):
        a[x].append((y,c))
        a[y].append((x,c))

    for j in range(n-1):
        edge(j, j+1, 2*p*(1+(3*j+n)%5))
        edge(n+j, n+j+1, 2*p*(1+(j+n)%4))
    for j in range(n):
        edge(j, n+perm[j], p)
    baseline = sum(w for j in range(n-1) for t,w in a[j] if t==j+1)
    lengths = {w for _,w in walks(a,0,n-1)}
    assert gcd(*(b-baseline for b in lengths)) == 2*p
    last = n+perm[-1]
    keep = {j for j in range(n-1)}
    keep.update(range(n,last+1) if perm[-1] >= (n-1)/2 else range(last,2*n))
    small = [[(t,c) for t,c in row if t in keep] for row in a]
    paths = list(walks(small,0,last))
    assert paths and all(n-1 not in route and cost+p in lengths for route,cost in paths)
    return len(paths)


def move(route, a, b):
    step = 1 if b > a else -1
    route.extend(range(a+step,b+step,step))


def sweep(p, g, x_left, rev, right_exit):
    # Work toward the side of the X segment or leave through the far Y leg.
    n = 6*g+7
    x = list(range(n)) if x_left else list(range(n,2*n))
    y = list(range(n,2*n)) if x_left else list(range(n))
    if rev:
        y.reverse()
    mid=n//2
    far_y = x_left == right_exit
    end = 2*n-1 if right_exit else 0
    if far_y:
        target=y.index(end)
    else:
        target=x.index(end)
    sign = 1 if target>mid else -1
    steps = list(range(mid+sign,target,sign))
    valx=[0]
    valy=[0]
    for i in range(n-1):
        valx.append(valx[-1]+rng.randint(1,9)*2*p)
        valy.append(valy[-1]+rng.randint(1,9)*2*p)
    possible={0: []}
    for k in range(g):
        a,b,c=steps[3*k:3*k+3]
        gain = {(u,v):2*p+abs(valy[u]-valy[v])-abs(valx[u]-valx[v])
                for u,v in ((a,b),(a,c),(b,c))}
        assert gcd(*gain.values()) == 2*p
        q = possible.copy()
        for r,choices in possible.items():
            for pair,t in gain.items():
                q.setdefault((r+t)%g, choices+[pair])
        possible=q
    assert set(possible)==set(range(0,g,gcd(g,2*p)))
    assert {(v+a)%g for v in possible for a in range(2*p)}==set(range(g))
    for residue,choices in possible.items():
        path=[x[mid]]
        pos=mid
        total=0
        for u,v in choices:
            move(path,x[pos],x[u])
            path.append(y[u])
            move(path,y[u],y[v])
            path.append(x[v])
            total+=2*p+abs(valy[u]-valy[v])-abs(valx[u]-valx[v])
            pos=v
        move(path,x[pos],x[target])
        if far_y:
            path.append(y[target])
        assert path[-1]==end and len(set(path))==len(path) and total%g==residue
    return len(possible)


routes = paths = 0
for n in (5,6,7):
    for perm in permutations(range(n)):
        paths += last_return(n, perm,rng.randint(1,15))
        routes += 1
print("Last-rung orders and path lifts",routes,paths)
total=0
for p in (1,2,3,4,5,6,7,9,11,12,15,18):
    for g in range(1,31):
        for i in range(8):
            total+=sweep(p,g,bool(i&1),bool(i&2),bool(i&4))
print("Cell exit detour sets traced",total)

cases=0
for w in range(2,160):
    for p in range(1,101):
        initial=2*p*rng.randrange(1,3000)
        q=2**rng.randrange(5,46)
        target_arm=2*p*rng.randrange(1,400)+q%(2*p)
        assert any((initial+target_arm+2*p*i-q)%w==0 for i in range(w))
        cases+=1
print("Adaptive terminal residue choices",cases)

both=0
for i in range(20000):
    sigma = 1 if i%2 else -1
    B=2**rng.randrange(10,48)
    e=2**rng.randrange(12,35)
    R=e*2**20
    j=R-sigma*2*e+rng.randrange(-e+1,e)
    p=rng.randint(1,175)
    straight=j*B+rng.randrange(-B+1,B)
    other=rng.randrange(1,B+1)
    first=rng.randrange(1,B//(2*p))*2*p+(R*B-straight-other)%(2*p)
    wanted=sigma*(B*R-straight-first-other)
    assert wanted%(2*p)==0 and (e-4)*B <= wanted <= (3*e+4)*B
    assert straight+first+other+sigma*wanted==B*R
    both+=1
print("Signed cell displacements",both)
