"""Recover complementary lifts from signed alternating square layers."""
from collections import Counter
from itertools import combinations, product
from random import Random


def first_cycle(n, present, balanced):
    nbr = [[] for _ in range(n)]
    for i,j,h in sorted(present):
        nbr[i].append((j,h))
        nbr[j].append((i,h))

    def visit(start, cur, path, vertices, sign):
        for nxt,h in nbr[cur]:
            e=(min(cur,nxt),max(cur,nxt),h)
            if nxt < start or e in path:
                continue
            if nxt==start:
                if not balanced or sign==h:
                    return vertices,path+[e]
            elif nxt not in vertices:
                c=visit(start,nxt,path+[e],vertices+[nxt],sign^h)
                if c is not None:
                    return c
        return None
    for i in range(n):
        c=visit(i,i,[],[i],0)
        if c is not None:
            return c
    return None


def lift(vs, edges, switch):
    # A physical mark has the two real vertices 2*i and 2*i+1.
    old=set()
    marks=Counter()
    for start in (0,1):
        price=start
        path=[]
        for j,(x,y,h) in enumerate(edges):
            v=vs[j]
            assert {x,y}=={v,vs[(j+1)%len(vs)]}
            path.append(2*v+price)
            if j in switch:
                price^=1
                path.append(2*v+price)
                marks[v]+=1
            a=2*v+price
            price^=1-h
            b=2*vs[(j+1)%len(vs)]+price
            assert (min(a,b),max(a,b)) not in old
            old.add((min(a,b),max(a,b)))
        assert price==start and len(path)==len(set(path))
        assert sum((x^y)==1 for x,y in zip(path,path[1:]+path[:1]))==len(switch)
        assert len(switch)>=3
    assert len(old)==2*len(vs)
    return sum(marks.values())


def test(n,layer,counts):
    active=set(layer)
    reward=0
    simple=len({(x,y) for x,y,_ in layer})==len(layer)
    edges={(x,y) for x,y,_ in layer}
    triangle=any({(i,j),(i,k),(j,k)}<=edges for i,j,k in combinations(range(n),3))
    while True:
        c=first_cycle(n,active,True)
        if c is None:
            break
        vs,es=c
        assert len(es)>=3
        reward+=lift(vs,es,set(range(len(es))))
        counts["balanced"]+=1
        active.difference_update(es)
    blocks=0
    while True:
        c=first_cycle(n,active,False)
        if c is None:
            break
        vs,es=c
        assert sum(e[2] for e in es)%2==1
        if len(vs)>=4:
            reward+=lift(vs,es,set(range(1,len(vs))))
            counts["one omission"]+=1
        else:
            counts["discarded short cycles"]+=1
        active.difference_update(es)
        blocks+=len(vs)-1
    assert blocks+len(active)<=n-1
    bound=4 if not simple else 3 if triangle else 2
    loss=2*len(layer)-reward
    assert loss<=bound*(n-1)
    counts["sharp loss"]+=int(loss==bound*(n-1))
    counts["layers"]+=1
    return loss


def main():
    rng=Random(730193)
    counts=Counter()
    for n in range(2,5):
        edges=[(a,b,h) for a,b in combinations(range(n),2) for h in (0,1)]
        for x in range(1 << len(edges)):
            test(n,[e for j,e in enumerate(edges) if x>>j&1],counts)
    for n in range(5,10):
        for _ in range(80):
            layer=[(a,b,h) for a,b in combinations(range(n),2)
                   for h in (0,1) if rng.randrange(3)==0]
            test(n,layer,counts)
    for n in range(3,20,2):
        pairs=[(0,i,h) for i in range(1,n) for h in (0,1)]
        assert test(n,pairs,counts)==4*(n-1)
        simple=[(0,i,1) for i in range(1,n)]+[(i,i+1,1) for i in range(1,n,2)]
        assert test(n,simple,counts)==3*(n-1)
    print("signed square systems", dict(sorted(counts.items())))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
