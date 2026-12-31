"""Nested last-two choices from each end, including interrupted runs."""
from collections import Counter
from itertools import product
from random import Random
R=Random(301297)
C=Counter()


def path(a,b):
    step=1 if a<=b else -1
    return list(range(a,b+step,step))


def example(d):
    # Coordinates on one parent cell. The order is genuine, the small
    # constants only test the geometry, not the asymptotic coverage.
    l=-400
    r=950
    x=[0]
    z=[500]
    for i in range(3*d+2):
        x.append(x[-1]+(1 if i%3==1 else R.randint(1,5)))
        z.append(z[-1]-(1 if i%3==1 else R.randint(1,5)))
    w=[((b-a)%d)+d for a,b in zip(x,z)]
    who=R.randrange(2)
    p=1<<R.randint(1,5)
    arm=[("cap",t) for t in range(1,p)]+["label"]

    def start(side,bits):
        Z=[x,z]
        P=[l if side==0 else r]
        def cross(j):
            P.extend(path(P[-1],Z[side][j])[1:])
            S=[(j,a) for a in range(1,w[j])]
            P.extend(S if side==0 else S[::-1])
            P.append(Z[1-side][j])
        for j,bit in enumerate(bits):
            cross(3*j)
            side=1-side
            cross(3*j+1+bit)
            side=1-side
        if side!=who:
            cross(3*d)
            side=1-side
        P.extend(path(P[-1],Z[who][-1])[1:])
        P.extend(arm)
        assert len(P)==len(set(P))
        assert P[-1]=="label"
        C["separate caps"]+=1
        return len(P)-1

    A=set()
    B=set()
    for bits in product((0,1),repeat=d):
        A.add((l+start(0,bits))%d)
        B.add((r-start(1,bits))%d)
    assert A==B
    assert len(A)==(d if d%2 else d//2)
    C["equal classes"]+=1


for _ in range(7):
    for d in range(1,10):
        example(d)

for _ in range(15000):
    d=R.randint(1,65536)
    Q=d+R.randrange(100)
    L=1<<(2000*Q*Q).bit_length()
    use=R.choice((9,18))
    D=8*L if use==9 else 16*L
    a=R.randint(L//4,3*L//4-d)
    b=R.randint(L//4,3*L//4)
    excess=(use-1)*L+1+a+b-D
    a+=(-excess)%d
    excess=(use-1)*L+1+a+b-D
    assert excess%d==0
    eachmin=(Q*Q+d-1)//d*d
    eachmax=L//(3*d)*d
    assert (use-1)*eachmin<=excess<=(use-1)*eachmax
    actual=0
    for left in range(use-2,-1,-1):
        price=min(eachmax,excess-actual-left*eachmin)
        assert price>=eachmin and price%d==0
        actual+=price
    assert (use-1)*L+1+a+b-actual==D and D&(D-1)==0
    C["target "+str(use)]+=1
for key,count in sorted(C.items()):
    print(key,count)
