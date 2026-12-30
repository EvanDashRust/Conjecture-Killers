"""Finite path and hit-order controls for rail_reactivation.md."""
from collections import Counter
from itertools import permutations, product, combinations


def add(G,u,v):
    assert u!=v and v not in G[u]
    G[u].add(v)
    G[v].add(u)


def fresh(G):
    G.append(set())
    return len(G)-1


def switch(G,x,y,d):
    first=len(G)
    a,b=fresh(G),fresh(G)
    add(G,x,a)
    add(G,b,y)
    add(G,a,b)
    v=a
    for _ in range(d):
        w=fresh(G)
        add(G,v,w)
        v=w
    add(G,v,b)
    return set(range(first,len(G)))


def lengths(G,z):
    stack=[(0,)]
    while stack:
        p=stack.pop()
        if p[-1]==z:yield len(p)-1
        else:stack.extend(p+(v,) for v in G[p[-1]] if v not in p)


def trial(n,x,y,kind,stats):
    for a,b in product((1,2),repeat=2):
        G=[set() for _ in range(n+1)]
        for i in range(n):add(G,i,i+1)
        if kind=='self' or kind=='hub':
            k=0 if kind=='self' else fresh(G)
            L=switch(G,x,k,a)
            R=switch(G,y,k,b)
            legal=L|R|{n}
            if k:legal.add(k)
        else:
            L=switch(G,*x,a)
            R=switch(G,*y,b)
            legal={n}
            if y[0]<x[1]:legal.update(L)
            if x[0]<y[1]:legal.update(R)
        seen={0,1}
        todo=[1]
        while todo:
            for u in G[todo.pop()]-seen:
                seen.add(u)
                todo.append(u)
        assert len(G)==len(seen)
        for t in legal:
            values=set(lengths(G,t))
            assert max(values)>=2
            assert any(v+1 in values or v+2 in values for v in values)
            stats[kind]+=1


def main():
    stats=Counter()
    n=7
    for x,y in combinations(range(2,n+1),2):
        for kind in ('self','hub'):
            trial(n,x,y,kind,stats)
    for x,y in combinations(list(combinations(range(1,n+1),2)),2):
        if len(set(x+y))<4 and not (x[0]==y[0] or x[1]==y[1]):continue
        if x[1]<y[0]:kind='ordered'
        elif len(set(x+y))==3:kind='shared'
        else:kind='overlap'
        trial(n,x,y,kind,stats)
    print('last-hit tests',dict(stats))
    orders=0
    for r in range(2,9):
        for P in permutations(range(r)):
            eligible=any(P[i]<P[j] for i,j in combinations(range(r),2))
            assert eligible or tuple(P)==tuple(reversed(range(r)))
            orders+=1
    print('last-hit orders',orders)
    for n in (3,5):
        a=(n-1)//2
        survives=[]
        for x in set(range(n))-{0,a}:
            if all(abs(n-2*((x-p)%n)) not in (1,2) for p in (0,a)):
                survives.append(x)
        assert survives==([] if n==3 else [1])
        print('switch length',n,'surviving hit offsets',survives)


if __name__=='__main__':main()
