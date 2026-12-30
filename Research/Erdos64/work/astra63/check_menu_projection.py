"""Arithmetic checks for menu_projection.md. Standard Python with assertions."""
from itertools import combinations
from random import Random
from math import gcd

def split(u,p):
    a,b=1,u
    while (q:=gcd(b,p))>1:
        a*=q
        b//=q
    assert gcd(a,b)==gcd(b,p)==1 and a*b==u
    return a,b

def check(U,p,menus,origins):
    assert U%2==0
    u=U
    while u%2==0:u//=2
    a,b=split(u,p)
    S={0}
    for i in range(a-1):
        M=menus[i%len(menus)]
        assert M[0]%U==p%U and gcd(u,*M)==1
        Z={(x+v-p)%u for x in S for v in M}
        assert len({x%a for x in Z})>=i+2
        S=Z
    nonone=0
    for start in origins:
        r=next(x for x in S if (start+x-1)%a==0)
        w=next(j for j in range(b) if (start+r+2*p*j-1)%b==0)
        A=start+r+2*p*w
        assert gcd(A,u)==1
        nonone+=bool((A-1)%u)
        target=1<<(U.bit_length()+3)
        assert any((A*k-target)%U==0 for k in range(4*U+2,6*U+1,2))
    return len(origins),nonone

def main():
    rng=Random(64004)
    count=nonone=0
    for m in range(2,121,2):
        for p in range(1,m+1):
            menus=[[p,1]]
            for i in range(6):
                M=[p,rng.randrange(1,4*m),rng.randrange(1,4*m)]
                if gcd(m,*M) in (1,2):menus.append(M)
            rng.shuffle(menus)
            a,b=check(m,p,menus,range(m))
            count+=a
            nonone+=b
    for m in (30,90,150,270,450,630):
        a,b=check(m,6,[(6,10,15)],range(m))
        count+=a
        nonone+=b
    assert nonone>0
    print('initial residues',count)
    print('corrected to a unit different from one',nonone)
    print('included 6, 10, 15 as a single price menu')
if __name__=='__main__':
    assert __debug__
    main()
