"""Controls of actual routes to the attachment and the end-graph correction."""
from itertools import combinations
from math import gcd
from random import Random

r = Random(64561)
pi = 0
for p in range(1,129):
    q = 4*p
    base = q & -q
    for w in range(2,150):
        for _ in range(3):
            a = 2*p*r.randrange(1000)
            assert any((a+2*p*t-2*p)%w==0 for t in range(w))
            j0 = 2*r.randrange(1,20000)
            gain = q*r.randrange(-200,201)+base
            target = 2**r.randrange(19,600)
            for skip in range(q+1):
                if target%q==base%q:
                    break
                target*=2
            assert target%q==base%q
            j=next(j for j in range(j0,j0+2*w,2) if (j*2*p+gain-target)%w==0)
            assert j%2==0 and (target-gain)%gcd(4*p,w)==0
            pi+=1
print("One-gain congruences and even lengths",pi)
# Exact exponent slack in units of 10^-13 on B, 10^-3 on z.
assert 100>10>1 and 10000-100>10
assert 250-184>14 and 120+2-1>100+5
chunks=0
for k in range(1,13):
    for total in range(5*k,14*k+1):
        for i in range(total-3*k+1):
            j=((i+k-1)//k)*k
            assert i<=j and j+k<=i+3*k and j+k<=total
            chunks+=1
print("Short chunk inclusions",chunks)

def paths(graph,a,b):
    todo=[(a,)]
    while todo:
        path=todo.pop()
        if path[-1]==b:
            yield path
            continue
        for v in graph[path[-1]]:
            if v not in path:
                todo.append(path+(v,))

def first_hit(graph,root,targets,avoid):
    q=[(root,)]
    seen={root}
    for path in q:
        if path[-1] in targets:
            return path
        for v in graph[path[-1]]:
            if v not in seen and v not in avoid:
                seen.add(v)
                q.append(path+(v,))
    return None

cases=0
for n in range(3,12):
    for it in range(370):
        adj=[set() for _ in range(n)]
        def edge(i,j):
            adj[i].add(j)
            adj[j].add(i)
        for i in range(1,n-2):
            edge(i,r.randrange(i+1,n-1))
        for a in (0,n-1):
            edge(a,r.randrange(1,n-1))
        for i,j in combinations(range(n),2):
            if (i,j)!=(0,n-1) and r.random()<.13:
                edge(i,j)
        all_routes=list(paths(adj,0,n-1))
        route=max(all_routes,key=len)
        s=len(route)-1
        eligible=set().union(*map(set,all_routes))-{0,n-1}
        core=[set() for _ in adj]
        for pp in all_routes:
            for i,j in zip(pp,pp[1:]):
                core[i].add(j)
                core[j].add(i)
        for v in eligible:
            way=first_hit(core,v,set(route[1:-1]),{0,n-1})
            assert way and len(way)<=2*s+1
            j=route.index(way[-1])
            stem = route[:j+1] if j*2>=s else route[:j-1:-1]
            full=stem+way[-2::-1]
            assert full[-1]==v and len(set(full))==len(full)
            assert s<=2*(len(full)-1)<=6*s
            assert not set(full[1:])&{0,n-1}
            cases+=1
print("Proper approaches in connected open cores",cases)
