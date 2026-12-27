"""Small route checks for the projected pairs and flipped contacts."""
from itertools import combinations, product
from collections import Counter

assert __debug__
stats=Counter()


def add(edges,x,y):
    assert x!=y
    edges.add(frozenset((x,y)))


def links(edges,n,signs):
    flips={}
    for pair,sign in zip(combinations(range(n),2),signs):
        flips[frozenset(pair)]=sign
        i,j=pair
        for a in (0,1):
            add(edges,(i,a),(j,a^sign))
    return flips


def path(vertices,start,flips):
    out=[]
    for i,v in enumerate(vertices):
        if i:
            start ^= flips[frozenset((v,vertices[i-1]))]
        out.append((v,start))
    return out


def test_cycle(E,Q,length,powers=(1,2,4)):
    assert len(Q)==length and length>=3
    assert len(set(Q))==length
    assert all(frozenset((a,b)) in E for a,b in zip(Q,Q[1:]+Q[:1]))
    for p in powers:
        C=[]
        for i,a in enumerate(Q):
            C.append(a)
            C.extend(("aux",i,k) for k in range(1,p))
        assert len(C)==len(set(C))==p*length
        stats["private subdivisions"]+=1


def plain():
    for n in range(3,6):
        for signs in product(range(2),repeat=n*(n-1)//2):
            E=set()
            F=links(E,n,signs)
            for k in range(3,n+1):
                V=list(range(k))
                a=path(V+[0],0,F)
                if a[0]==a[-1]:
                    test_cycle(E,a[:-1],k)
                    stats["no switch"]+=1
                else:
                    b=path(V,1,F)
                    test_cycle(E,a[:-1]+b,2*k)
                    stats["switch"]+=1
            for k in range(2,n+1):
                V=list(range(k))
                P=path(V,0,F)
                Q=path(V,1,F)
                for shared in (False,True):
                    y="y"
                    z="y" if shared else "z"
                    H=E.copy()
                    for i in (0,1):
                        add(H,(0,i),y)
                        add(H,(k-1,i),z)
                    if shared:
                        test_cycle(H,P+[y],k+1)
                        stats["same true contact"]+=1
                    else:
                        test_cycle(H,P+[z]+Q[::-1]+[y],2*(k+1))
                        stats["different true contacts"]+=1


def flipped():
    # Only the indicated disjoint path edges, two true flips per
    # even cycle or one plus its private fork for odd cycles.
    for lengths in ((),(2,),(3,),(2,5)):
        for arms in (None,(0,0),(0,3),(1,2),(2,4),(4,7)):
            if not lengths and not arms:
                continue
            for shared in ((False,True) if arms else (False,)):
                E=set()
                groups=[]
                pointer=0
                for idx,r in enumerate(lengths+(arms or ())):
                    V=list(range(pointer,pointer+r+1))
                    pointer+=r+1
                    F={}
                    for i,j in zip(V,V[1:]):
                        d=(i+j//2)%2
                        F[frozenset((i,j))]=d
                        for side in (0,1):
                            add(E,(i,side),(j,side^d))
                    add(E,(V[0],0),(V[0],1))
                    P=path(V,0,F)
                    Q=path(V,1,F)
                    if idx<len(lengths):
                        add(E,(V[-1],0),(V[-1],1))
                        C=P+Q[::-1]
                        test_cycle(E,C,2*r+2,(1,))
                    else:
                        x="shared" if shared else "fork"+str(idx)
                        add(E,(V[-1],0),x)
                        add(E,(V[-1],1),x)
                        C=P+[x]+Q[::-1]
                        test_cycle(E,C,2*r+3,(1,))
                    groups.append(C)
                for i,C in enumerate(groups):
                    for j,D in enumerate(groups[:i]):
                        overlap=set(C)&set(D)
                        assert overlap==({"shared"} if shared and
                                         j>=len(lengths) else set())
                forced=sum(r+1 for r in lengths)+(sum(arms)+3 if arms else 0)
                assert sum(map(len,groups))==2*forced
                stats["flip prices"]+=1


if __name__=="__main__":
    plain()
    flipped()
    print(sorted(stats.items()))
    print("OK")
