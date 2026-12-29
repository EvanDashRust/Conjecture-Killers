"""Finite control of BFS slab decomposition and simultaneous price sums."""
from collections import deque
from itertools import product
from random import Random


def distances(G, s):
    q=deque([s])
    vals={s:0}
    while q:
        x=q.popleft()
        for y in G[x]:
            if y not in vals:
                vals[y]=vals[x]+1
                q.append(y)
    return vals


def prices(G, s, t, keep):
    vals=set()
    todo=[(s,frozenset([s]))]
    while todo:
        x,U = todo.pop()
        if x==t:
            vals.add(len(U)-1)
            continue
        for y in (G[x]&keep)-U:
            todo.append((y,U|{y}))
    return vals


def check(G,s,t,T):
    D=distances(G,s)
    assert len(D)==len(G)
    d=D[t]
    full=prices(G,s,t,set(G))
    assert min(full)==d
    damage=0
    tests=0
    for r in range(T+1):
        reserved=set()
        cost={0}
        sectors=0
        for a in range(r,d-T+1,T+1):
            levels={v for v in G if a<=D[v]<=a+T}
            boundary={v for v in G if D[v] in (a,a+T)}
            damage+=len(boundary)
            assert not reserved&levels
            reserved.update(levels)
            assert all(G[v]<=levels for v in levels-boundary)
            path=[t]
            while D[path[-1]]>0:
                path.append(next(v for v in G[path[-1]] if D[v]+1==D[path[-1]]))
            path.reverse()
            lo,hi=path[a],path[a+T]
            opts=prices(G,lo,hi,levels)
            assert min(opts)==T
            cost={x+y for x in cost for y in opts}
            sectors+=1
            tests+=1
        out=d-T*sectors
        assert out>=0
        assert {x+out for x in cost}<=full
    assert damage<=2*len(G)
    return tests


def main():
    assert __debug__
    rng=Random(64)
    count=tests=0
    for d in range(3,18):
        for _ in range(15):
            G={i:set() for i in range(d+1)}
            def add(x,y):
                G[x].add(y)
                G[y].add(x)
            for i in range(d):
                add(i,i+1)
            for a in rng.sample(range(1,d),min(d-1,6)):
                z=len(G)
                G[z]=set()
                add(a-1,z)
                if rng.choice((0,1)):
                    add(a,z)
                if rng.choice((0,1)):
                    add(a+1,z)
            for T in range(1,d):
                tests+=check(G,0,d,T)
                count+=1
    print('Width choices',count)
    print('Slabs audited',tests)
    print('Boundary and simultaneous passage tests passed.')


if __name__=='__main__':
    main()
