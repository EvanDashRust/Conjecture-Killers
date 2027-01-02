"""Finite grid certificate for the all-level construction. No numerical minimum."""
from collections import Counter
from itertools import product

WORD="...BbbBbabaBaAbabAbbaBabBaaAbBbBBAbbaAabAAABbAbbbaBabaaaAaaaaBaaAbAaAababAbBBAAAAbaBaBBBbaaaabBABaAabbBaaaBAbbbAABbaAaABAABBAABB"


def grid():
    assert len(WORD)==128
    U,V=[set(),set()],[set(),set()]
    color={}
    for i,c in enumerate(WORD,1):
        if c==".":
            continue
        j=int(c.lower()=="b")
        color[i]=color[(-i)%256]=j
        U[j].add((-i)%256)
        (V if c.islower() else U)[j].add(i)
    tables=[]
    for j in range(2):
        T={}
        for u,v in product(sorted(U[j]),sorted(V[j])):
            T.setdefault((u+v)%256,(u,v))
        assert set(T)==set(range(256))
        tables.append(T)
    return U,V,color,tables


def circle(x):
    return abs((x+128)%256-128)


def test():
    U,V,col,T=grid()
    cnt=Counter()
    left=U[0]|U[1]
    right=V[0]|V[1]
    assert not left&right
    assert all(4<=x<=120 for x in right)
    for u,v in product(left,right):
        assert circle(u-v)>=1
        cnt["low-low ordered"]+=1
    for x,y in product(right,repeat=2):
        assert circle(x+y)>=8
        cnt["low-low fork"]+=1
    for z in range(256):
        for label in (0,1):
            if col.get(z,label)!=label:
                continue
            for x in U[1-label]|V[1-label]:
                assert min(circle(x-z),circle(x+z))>=1
                cnt["opposite colors"]+=1
    # Distinct high masks live at powers Q/2^j. Use Q=512 in units
    # of the smallest power. The 2-adic valuations separate differences.
    Q=512
    diffs={}
    for j in range(10):
        p=Q>>j
        for i in range(1,j+3):
            difference=(p<<i)-p
            assert difference not in diffs
            diffs[difference]=p
    cnt["distinct high targets"]=len(diffs)
    # Same high scale means the indices agree mod five. At a binary
    # fork the time-one source uses opposite colors on the two sides.
    for a,b in product(range(1,31),repeat=2):
        if (a-b)%5 or a==b==1:
            continue
        da=-4 if a%5==1 else -2
        db=-4 if b%5==1 else -2
        assert 2*(a+b)+da+db>0
        cnt["equal scale fork controls"]+=1
    # For w=1024 check every phase of a low price. Work in integers.
    w=1024
    b=256*w
    for i in range(b//2):
        k=(4*i+w//2)//w
        for table in T:
            u,v=table[k%256]
            start=(u*w-k*(w//2))%b
            assert start+w//16<b
            for x in (start,start+w//16):
                assert abs((2*i+x-u*w+b//2)%b-b//2)<=5*w//16
                assert abs((2*i-x-v*w+b//2)%b-b//2)<=5*w//16
            cnt["rounded phases"]+=1
    return cnt


if __name__=="__main__":
    U,V,col,T=grid()
    print("U,V,sum",(len(U[0]),len(V[0]),len(T[0])),(len(U[1]),len(V[1]),len(T[1])))
    print(sorted(test().items()))
