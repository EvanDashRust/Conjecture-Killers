"""Arithmetic checks for private_rigid.md. Integer menus need not be realizable."""
from itertools import combinations, product
from random import Random


def excess(A):
    b=sorted(set(A))
    m=-b[0]
    a=b[0]
    old=a
    for y in b:
        if y>old+1:
            a=y
        m=max(m,y-2*a)
        old=y
    return m


def budget():
    menus=[c for j in range(1,5) for c in combinations(range(1,9),j)]
    n=0
    for A,B in product(menus,repeat=2):
        C={a+b+3 for a,b in product(A,B)}
        val=excess(C)+min(C)
        assert val>=excess(A)+A[0]+excess(B)+B[0]
        assert val>=max(0,excess(A))+max(0,excess(B))
        n+=1
    print("Independent serial menu checks",n)


def expansions():
    rng=Random(512516)
    n=0
    for _ in range(7000):
        J=rng.randrange(1,100)
        h=rng.randrange(1,1000)
        k=initial=rng.randrange(1,J+1)
        count=0
        B=rng.randrange(3,401)
        tax=B+1
        for fork in range(rng.randrange(J+1)):
            if k==J:
                break
            steps=rng.randrange(1,h+1)
            tax+=2*(steps-1)+(30*B+1)
            count+=steps
            k+=rng.randrange(1,J-k+1)
        for stop in range(k):
            steps=rng.randrange(1,h+1)
            tax+=2*(steps-1)+(2*B+1)
            count+=steps
        tax+=B*rng.randrange(J+1)
        assert count <= 2*J*h and tax<=(64*J+1)*(B+1)+4*J*h
        for raw in range(7):
            for joins in range(1,raw+2):
                assert joins-(raw-1)<=2
                n+=1
    print("Branch and stop charges",n)


def scales():
    n=0
    for j in (200, 400, 800, 1600, 3200, 6400):
        p=1<<j
        L=1+(2*p+1).bit_length()
        for b in range(25):
            W=p//L**b
            if W*W < p*L*(1<<62):
                continue
            T=W//((1<<46)*L)
            assert T>0
            J=2*p//(T+1)
            h=W//(16*J)
            mu=W//(8*J)
            B=W//(512*J)
            E=(1<<38)*T*(1+T.bit_length())
            assert W>3*E+(64*J+1)*(B+1)+4*J*h+J*(1+mu)
            assert 128*3*E <= 3*W
            assert h>=1 and mu>=1 and B>=3
            n+=1
    print("Finite trigger arithmetic (before tree exclusion)",n)


if __name__=="__main__":
    budget()
    expansions()
    scales()
