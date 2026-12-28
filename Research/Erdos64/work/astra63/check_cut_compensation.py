"""Finite controls for the compensation and three-port calculations."""

from itertools import combinations

def span(a,b):
    return set(range(a,b+1))

def powers(start,end):
    return 2**max(2,(start-1).bit_length())<=end

def graph(edges):
    adj={}
    for a,b in edges:
        assert a!=b and b not in adj.get(a,())
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    return adj

def paths(H,x,y):
    stack=[(x,)]
    while stack:
        P=stack.pop()
        if P[-1]==y:
            yield P
        else:
            stack.extend(P+(v,) for v in H[P[-1]]-set(P))

def cycles(H):
    for a in H:
        stack=[(a,)]
        while stack:
            P=stack.pop()
            if len(P)>=3 and P[1]<P[-1] and a in H[P[-1]]:
                yield P+(a,)
            for v in H[P[-1]]-set(P):
                if v>a:
                    stack.append(P+(v,))

def prices(H,x,y):
    return {len(p)-1 for p in paths(H,x,y)}

def triples():
    H=graph([(5,0),(0,6),(6,4),(4,3),(3,5),(5,1),(1,3),(6,2),(2,4)])
    assert {len(C)-1 for C in cycles(H)}=={3,5,6,7}
    assert prices(H,1,2)==span(3,6)
    for v in (1,2):
        assert prices(H,0,v)==span(2,6)
    # x=0, y=1, t=2, s=3, q=4.
    T=graph([(0,3),(1,3),(3,4),(4,2),(0,4)])
    assert [prices(T,i,j) for i,j in combinations(range(3),2)]==[{2,3},{2,3},{3,4}]
    T=graph([(0,3),(1,4),(2,5),(3,4),(4,5),(3,5)])
    assert all(prices(T,i,j)=={3,4} for i,j in combinations(range(3),2))
    print('Donor and two marker menus agree')

def cut_tests():
    rows=[((-1,1),{}),((-1,1,-1),{(0,2):-2}),
          ((-1,1,0),{(0,2):-1,(1,2):1}),((-1,1,1),{(1,2):2}),
          ((-2,2,-2),{(0,2):-4}),((-2,2,2),{(1,2):4})]
    count=0
    for inc,expected in rows:
        k=len(inc)+1
        links=[(i,k+i) for i in range(k-1)]
        p,q=k-1,2*k-1
        G=graph(list(combinations(range(k),2))+list(combinations(range(k,2*k),2))+links)
        def used(P):
            edges={tuple(sorted(e)) for e in zip(P,P[1:])}
            return tuple(i for i,e in enumerate(links) if e in edges)
        pairs={}
        for C in cycles(G):
            ids=used(C)
            assert len(ids) in [0,2]
            d=sum(inc[i] for i in ids)
            if d:
                pairs[ids]=d
            count+=1
        assert pairs==expected
        for P in paths(G,p,q):
            ids=used(P)
            assert len(ids) in [1,3]
            assert abs(sum(inc[i] for i in ids))<=-inc[0]
            count+=1
    print(count,'cut cycles and endpoint passages')

def arithmetic():
    count=0
    offsets=[(-1,1),(-2,2),(-1,3),(-1,2),(-2,0),(-3,0)]
    for a in range(2,21):
        for c in range(1,14):
            w=a+c
            if w<5:
                continue
            I=span(a,2*a+c)
            local=set(offsets)
            for l in range(1,20):
                for p in range(1,20):
                    b=max(l+1,p)
                    d=min(l+1,p)
                    if 2*b-d<=c+3 and b-d<=w-4:
                        local.add((2-b,6-d))
                    if w>=7 and abs(l-p)<=2 and 2*b-d>c+3:
                        assert d>=c-2
            for lo,hi in local:
                C=span(a-lo,2*a+c-hi)
                assert C and min(C)>=1 and max(C)-2*min(C)>=-5
                assert {x+d for x in C for d in span(lo,hi)}<=I
                for L in range(2,101):
                    assert powers(L+min(C),2*L+3+max(C))
                count+=1
    for l in range(2,2049):
        assert powers(l+3,2*l+4)
    print(count,'offset intervals and 2047 common-edge windows')

if __name__=='__main__':
    triples()
    cut_tests()
    arithmetic()
