"""Finite controls for microscopic_transfer.md."""
from itertools import permutations,product
from math import comb
from random import Random
rng=Random(691)
assert __debug__


def rank(matrix):
    base={}
    for a in matrix:
        while a and a.bit_length() in base:a^=base[a.bit_length()]
        if a:base[a.bit_length()]=a
    return len(base)


def circuit(word,diag):
    # A word visit is (switch label, reversed occurrence bit).
    m=len(diag);pos=[[] for _ in range(m)]
    for j,(i,f) in enumerate(word):pos[i].append((j,f))
    A=[0]*m
    for i in range(m):
        ((a,f),(b,h))=pos[i]
        if diag[i]^f^h:A[i]|=1<<i
        for j in range(i):
            ((x,_),(y,_))=pos[j]
            if (a<x<b)^(a<y<b):A[i]|=1<<j;A[j]|=1<<i
    return rank(A)


def rewiring():
    total=0;nonzero=0
    for _ in range(5000):
        m=rng.randrange(3,48)
        word=[(i,0) for i in range(m)]*2
        rng.shuffle(word)
        diag=rng.choices([0,1],k=m)
        a=circuit(word,diag)
        k=rng.randrange(1, min(10,m))
        pts=[0]+sorted(rng.sample(range(1,2*m),k-1))+[2*m]
        chunks=[]
        for x,y in zip(pts,pts[1:]):
            if rng.choice([True,False]):
                chunks.append([(i,1-f) for i,f in word[x:y][::-1]])
            else:chunks.append(word[x:y])
        rng.shuffle(chunks)
        b=circuit(sum(chunks,[]),diag)
        assert abs(a-b)<=k
        total+=1;nonzero+=a!=b
    print("changed exterior rings",total,"rank differs",nonzero)


def progression():
    for R in range(101,1900,17):
        Q=R//100
        for d in (R//3+1,R,7*R,rng.randrange(R,100*R)):
            t=3*d//R+1
            assert 3*d/R<t<=6*d/R and 4*t*Q<d
            for sign in [1,-1]:
                u=0;res={0}
                for i in range(t):
                    u+=sign*rng.randrange(1,4*Q+1)
                    res.add(u%d)
                assert len(res)==t+1
    print("residue lengths and signed changes OK")


def sampling():
    for n in (200,300,500,700):
        s=50
        for h in range(1,21):
            exact=comb(n-h,s-h)/comb(n,s)
            assert exact>=((s-h+1)/n)**h
            # powers of n^beta relative to the residue capacity
            assert 3/20*h-1/10*h<=1+1e-12
    print("sampling through twenty intervals OK")


if __name__=="__main__":
    rewiring();progression();sampling()
    print("OK. No geometric or asymptotic comparison proof by computation.")
