"""Small finite fixtures for arbitrary_movable.md and class_directions.md.

The tree examples for the overlap count may have leaves far from S. The
charged directions therefore use only the full internal layers.
"""
from itertools import combinations
from collections import Counter
from random import Random


def connected_without(A, x):
    todo = [next(i for i in range(len(A)) if i != x)]
    seen = {todo[0],x}
    while todo:
        v = todo.pop()
        for w in A[v]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    return len(seen)==len(A)


def movable():
    graphs=pairs=0
    for n in range(3,7):
        E=list(combinations(range(n),2))
        for mask in range(1<<len(E)):
            if mask.bit_count()<n:
                continue
            adj=[set() for _ in range(n)]
            for j,(a,b) in enumerate(E):
                if mask>>j&1:
                    adj[a].add(b)
                    adj[b].add(a)
            if min(map(len,adj))<2:
                continue
            if any(not connected_without(adj,x) for x in range(n)):
                continue
            graphs+=1
            for s in range(n):
                targets=[x for x in range(n) if x!=s and len(adj[x])==2]
                if not targets:
                    continue
                prices=[0]*n
                def visit(v,path):
                    prices[v]|=1<<(len(path)-1)
                    for w in adj[v]-path:
                        visit(w,path|{w})
                visit(s,{s})
                assert any(prices[x]&((prices[x]>>1)|(prices[x]>>2))
                           for x in targets)
                pairs+=1
    print("2-connected graphs and tested sources",graphs,pairs)


def boundary():
    n=0
    for b in range(2,9):
        # Each of three equal-boundary children is a tree of b-1 sites.
        # All child vertices can survive simultaneous disconnection of one
        # child site by access to the common boundary.
        A=[set() for _ in range(b+3*(b-1))]
        def edge(x,y):
            A[x].add(y)
            A[y].add(x)
        for i in range(3):
            u=b+i*(b-1)
            for j in range(b-2):
                edge(u+j,u+j+1)
            for j in range(b):
                edge(j,u+min(j,b-2))
        assert all(connected_without(A,v) for v in range(len(A)))
        assert all(len(A[i])>=3 for i in range(b))
        n+=1
    print("Boundary triples",n)


def directions():
    rng=Random(515)
    a=4
    R=2*a
    depth=10
    n=2**(depth+1)-1
    A=[set() for _ in range(n)]
    for i in range(1,n):
        j=(i-1)//2
        A[i].add(j)
        A[j].add(i)
    def ball(v,e):
        level=[(e,v)]
        cells={e}
        for _ in range(R-1):
            level=[(y,x) for x,p in level for y in A[x] if y!=p]
            cells.update(x for x,p in level)
        return cells
    def charged(v,e):
        level=[(e,v)]
        sites={e}
        for _ in range(a-1):
            level=[(y,x) for x,p in level for y in A[x] if y!=p]
            sites.update(x for x,p in level)
        assert len(sites)>=2**(a-1)
        return sites
    roots=list(range(1,2**(depth-a+1)-1))
    tests=[]
    for v in roots:
        for e in A[v]:
            tests.append((v,ball(v,e),charged(v,e)))
    max_load=0
    for rep in range(800):
        S={v for v in roots if rng.randrange(3)}
        order=list(S)
        rng.shuffle(order)
        count=Counter()
        z=0
        for x in order:
            for v,full,small in tests:
                if x==v and full.isdisjoint(S):
                    z+=1
                    count.update(small)
            S.remove(x)
        assert max(count.values(),default=0)<=a
        assert z*2**(a-1)<=n*a
        max_load=max(max_load,max(count.values(),default=0))
    assert 15*(256**1000-255**1000)>8*256**1000
    print("Direction orders and maximum charge",rep+1,max_load)


if __name__=="__main__":
    movable()
    boundary()
    directions()
