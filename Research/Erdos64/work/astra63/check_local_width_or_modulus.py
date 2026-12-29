"""Independent physical parity and finite activation controls."""
from itertools import combinations
from math import gcd
from check_small_edit_descent import enumerate_paths


def central(n):
    pairs = list(combinations(range(n),2))
    hit = 0
    for mask in range(1 << len(pairs)):
        adj = [[] for _ in range(n)]
        for i,(x,y) in enumerate(pairs):
            if mask & (1<<i):
                adj[x].append((y,i))
                adj[y].append((x,i))
        if min(map(len,adj)) < 2:
            continue

        def outside(S,start):
            reach = {start}
            frontier = [start]
            while frontier:
                u=frontier.pop()
                for v,_ in adj[u]:
                    if v not in reach and v not in S:
                        reach.add(v)
                        frontier.append(v)
            return reach
        if any(len(outside({v},int(v==0)))!=n-1 for v in range(n)):
            continue
        trails = list(enumerate_paths(n,adj))
        top = [0,0]
        for e,_ in trails:
            top[e.bit_count()%2] = max(top[e.bit_count()%2],e.bit_count())
        m,p = sorted(top)
        if p<=2*m+1:
            continue
        for e,q in trails:
            if e.bit_count()!=p:
                continue
            sites=set(q)
            center=set(q[m+1:p-m])
            retained=set(sites)
            for v in center:
                for w,_ in adj[v]:
                    if w not in sites:
                        retained.update(outside(sites,w))
            colors={v:i%2 for i,v in enumerate(q)}
            todo=q[:]
            while todo:
                u=todo.pop()
                for v,k in adj[u]:
                    if v not in retained:
                        continue
                    if u in sites and v in sites and u not in center and v not in center and not ((e>>k)&1):
                        continue
                    if v not in colors:
                        colors[v]=1-colors[u]
                        todo.append(v)
                    assert colors[v] != colors[u]
            assert set(colors)==retained
            hit+=1
    return hit


def activation():
    count=0
    for r in range(1,5):
        for S in combinations([k for k in range(-8,9) if k],r):
            if gcd(*S)>2:
                continue
            offset=2048
            sums=1<<offset
            for h in S:
                for _ in range(64):
                    sums |= (sums<<h) if h>0 else (sums>>(-h))
            if min(S)*max(S)>0:
                sign=1 if max(S)>0 else -1
                assert all((sums>>(offset+sign*k))&1 for k in range(50,65,2))
            else:
                assert all((sums>>(offset+k))&1 for k in range(-8,9,2))
            count+=1
    return count


if __name__=="__main__":
    assert __debug__
    for n in range(3,7):
        print("order",n,"longest central path colorings",central(n))
    print("signed activation sets",activation())
