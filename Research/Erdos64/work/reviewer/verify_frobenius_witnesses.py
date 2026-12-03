"""Read-only independent replay. Uses polynomial resultants and no search routines."""
from fractions import Fraction
from functools import cache
import json
from math import gcd,lcm,isqrt
from pathlib import Path


def trim(A):
    while A and not A[-1]:A.pop()
    return A


def residue(A,B,p=None):
    A=trim(list(A))
    while len(A)>=len(B):
        off=len(A)-len(B)
        x=Fraction(A[-1],B[-1]) if p is None else A[-1]*pow(B[-1],-1,p)%p
        for j,b in enumerate(B):A[off+j]-=x*b
        if p is not None:A=[y%p for y in A]
        trim(A)
    return A


def resultant(A,B):
    if not B:return 0
    if len(B)==1:return abs(B[0]**(len(A)-1))
    R=residue(A,B)
    return abs(B[-1]**(len(A)-len(R))*resultant(B,R))


@cache
def norm(m,D):
    A=[1]*m;B=trim(list(D))
    v=resultant(A,B)
    assert v and int(v)==v
    return int(v)


def power_word(W):
    assert set(W)<={'+','-'} and len(W)>=4 and not len(W)&(len(W)-1)


def walk(W,m,i):
    power_word(W)
    c=[0]*m;h=0
    for a,sign in enumerate(W):
        yield h,tuple(c)
        j=i if a%2 else 1;d=1 if sign=='+' else -1
        if a%2:c[(h if d==1 else h-j)%m]+=d
        h=(h+j*d)%m
    yield h,tuple(c)


def generic(W,m,i):
    Z=list(walk(W,m,i));h,last=Z.pop()
    assert h==0 and len(set(last))==1
    seen={};val=1
    for h,c in Z:
        for b in seen.get(h,[]):
            d=[u-v for u,v in zip(c,b)]
            d=tuple(t-d[-1] for t in d[:-1])
            if next((t for t in d if t),0)<0:d=tuple(-z for z in d)
            val=lcm(val,norm(m,d))
        seen.setdefault(h,[]).append(c)
    return val


def mul(A,B,p):
    C=[0]*(len(A)+len(B)-1)
    for j,x in enumerate(A):
        for k,y in enumerate(B):C[j+k]=(C[j+k]+x*y)%p
    return C


def finite(W,F,p,m,i):
    Z=list(walk(W,m,i))
    V=[(h,tuple(residue(row,F,p))) for h,row in Z]
    assert V[0]==V[-1] and len(set(V[:-1]))==len(V)-1


def verify(path):
    data=json.loads(path.read_text());count=gener=finite_count=0;keys=set()
    for row in data:
        m,i=row['m'],row['i'];keys.add((m,i));num=0
        for W in row['universal']:
            num=gcd(num,generic(W,m,i));gener+=1
        assert num
        while num%2==0:num//=2
        while num%m==0:num//=m
        fields={}
        for f in row['finite']:
            p=f['p'];r=f['scalar']
            assert p>2 and p!=m and all(p%z for z in range(2,isqrt(p)+1))
            if r=='full':F=[1]*m
            elif isinstance(r,int):F=[(-r)%p,1]
            else:F=list(r)+[1]
            order=1
            while pow(p,order,m)!=1:order+=1
            assert len(F)==order+1
            assert not residue([1]*m,F,p)
            finite(f['word'],F,p,m,i)
            fields.setdefault(p,[]).append(F);finite_count+=1
        for p,S in fields.items():
            prod=[1]
            for F in S:prod=mul(prod,F,p)
            assert prod==[1]*m and num%p==0
            while num%p==0:num//=p
        assert num==1
        count+=1
    assert keys=={(m,j) for m in (5,7,11,13,17) for j in range(1,m//2+1)}
    print('verified normalized markings',count,'cyclotomic words',gener,'finite field words',finite_count)


if __name__=='__main__':
    verify(Path(__file__).with_name('frobenius_witnesses.json'))
