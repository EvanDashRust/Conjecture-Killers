"""Exact integer row-rank tests and fixed-price examples for turn_converse.md."""
from itertools import combinations, product
from math import gcd
from fractions import Fraction


def edge(x,y):
    return min(x,y),max(x,y)


def cycles(G):
    for x in range(len(G)):
        stack=[(x,)]
        while stack:
            path=stack.pop()
            if len(path)>=3 and x in G[path[-1]] and path[1]<path[-1]:
                yield path
            stack.extend(path+(w,) for w in G[path[-1]] if w>x and w not in path)


def connected(G, omit=()):
    left=set(range(len(G)))-set(omit)
    queue=[left.pop()]
    while queue:
        for v in G[queue.pop()]&left:
            left.remove(v)
            queue.append(v)
    return not left


def rank(rows):
    pivots={}
    for row in rows:
        x=list(row)
        for i,t in enumerate(x):
            if t==0:continue
            if i not in pivots:
                pivots[i]=x
                break
            y=pivots[i]
            z=[a*y[i]-b*t for a,b in zip(x,y)]
            d=gcd(*z) or 1
            x[:]=[a//d for a in z]
    return len(pivots)


def graph(n,E):
    G=[set() for _ in range(n)]
    for a,b in E:
        G[a].add(b);G[b].add(a)
    return G


def all_tests(n):
    pairs=list(combinations(range(n),2))
    series=turns=0
    for size in range(n-1,len(pairs)+1):
        for E in combinations(pairs,size):
            G=graph(n,E)
            if not connected(G):continue
            three=min(map(len,G))>=3 and all(connected(G,P) for P in pairs)
            if not three and n==6:continue
            C=list(cycles(G))
            labels=[(v,u,w) for v,N in enumerate(G) for u,w in combinations(sorted(N),2)]
            rows=[]
            for c in C:
                used={edge(c[i-1],v) for i,v in enumerate(c)}
                row=[int(pair in used) for pair in E]
                if three:
                    chosen={(v,*edge(c[i-1],c[(i+1)%len(c)])) for i,v in enumerate(c)}
                    row+=[int(e in chosen) for e in labels]
                rows.append(row)
            if three:
                assert rank(rows)==len(labels)-len(E)
                turns+=1
            rows=[r[:len(E)] for r in rows]
            cols={x for x in zip(*rows) if any(x)}
            assert rank(rows)==len(cols)
            series+=1
    return series,turns


if __name__=='__main__':
    for n in range(2,7):
        print('order, edge rank, angle rank',n,*all_tests(n))
    triples=set()
    for p in product((1,2),repeat=3):
        vals=tuple((Fraction(sum(p),2)-i) for i in p)
        assert all(sum(vals)-v==i for v,i in zip(vals,p))
        triples.add(tuple(sorted(vals)))
    assert len(triples)==4
    E=set(combinations(range(4),2))|set(combinations((0,1,4,5),2))
    G=graph(6,E)
    assert min(sum((i in S)!=(j in S) for i,j in E)
               for k in range(1,6) for S in combinations(range(6),k))==3
    def price(v,a,b):
        if v in (0,1) and min(a,b)>=2 and (a<=3)!=(b<=3):return 9-2*v
        return 8
    C=list(cycles(G))
    for c in C:
        assert sum(8+price(v,c[i-1],c[(i+1)%len(c)]) for i,v in enumerate(c))==16*len(c)
    assert price(0,2,3)+price(0,4,5)!=price(0,2,4)+price(0,3,5)
    print('triangle triples',len(triples),'shared-edge cycles',len(C))
