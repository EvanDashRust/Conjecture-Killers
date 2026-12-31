"""Finite arithmetic and tree-layout checks for residue_joining.md.

No existence of a physical dyadic-free realization or large expansion
sequence is asserted. Tests use Python's standard library.
"""
from collections import deque
from itertools import product, combinations
from math import gcd
from random import Random
rng=Random(713564)


def coefficients(values):
    M=max(values)
    d=gcd(*values)
    q=deque([0])
    parent={0:None}
    while q:
        x=q.popleft()
        for h in values:
            y=(x+h)%M
            if y not in parent:
                parent[y]=(x,h)
                q.append(y)
    x=d%M
    c={h:0 for h in values}
    while x:
        x,h=parent[x]
        c[h]+=1
    total=sum(h*k for h,k in c.items())
    assert (d-total)%M==0
    c[M]+=(d-total)//M
    assert sum(h*k for h,k in c.items())==d
    assert sum(abs(k) for k in c.values())<=2*M+1
    return d,c


def coretest():
    tested=0
    for n in range(1,16):
        for A in combinations(range(1,16),n):
            d,c=coefficients(A)
            # Mirror each signed choice. One group should give 2d.
            a=b=0
            for h,k in c.items():
                for _ in range(abs(k)):
                    lo=rng.randint(10,100)
                    hi=lo+2*h
                    if k<0:lo,hi=hi,lo
                    a+=lo
                    b+=hi
            assert b-a==2*d
            tested+=1
    return tested


def endpoint(x,d):
    i,j,v,p=[rng.randint(1,30)*d for _ in range(4)]
    p=x
    left,right=rng.randint(1,10)*d,rng.randint(1,10)*d
    # Coordinates relative to the independent exterior roots. Use a
    # minimal tree on four leaves plus the alternative a,b passage p.
    tree=left+v+right
    crossing=left+i+p+j+right
    delta=crossing-tree
    a=i+v+right
    b=j+right
    assert delta%d==0
    assert ((b-a-p)%(2*d)==0)==(delta%(2*d)==0)
    return delta,a,b


def trial(d,g):
    p=rng.randint(1,20)*d
    data=[endpoint(p,d) for _ in range(6)]
    good=[i for i in range(6) if data[i][0]%(2*d)==0]
    D=2**rng.randint(40,60)
    sigma,tau=rng.randint(0,1),rng.randint(0,1)
    c1=rng.randint(1,10*d)
    c2=(D-c1-(sigma+tau)*p)%g+g
    Q=10000*d
    if g==2*d and len(good)>=3:
        ready=good[:3]
        base=[(D//2-rng.randint(27*Q,30*Q))//d*d for _ in range(3)]
        i,j=next((i,j) for i,j in combinations(range(3),2) if (base[i]+base[j])%(2*d)==0)
        I,J=data[ready[i]],data[ready[j]]
        current=base[i]+base[j]+sigma*(I[2]-I[1])+tau*(J[2]-J[1])+c1+c2
        branch=0
    else:
        current=(D-rng.randint(54*Q,60*Q))//d*d+c1+c2
        if g==d:
            change=d*(2*rng.randint(0,8)+1)
            branch=1
        else:
            change=next(row[0] for row in data[2:] if row[0]%(2*d)!=0)
            branch=2
        assert (current-D)%d==0
        if (current-D)%(2*d):current+=change
    assert (D-current)%(2*d)==0
    assert 0<=D-current<=70*Q
    assert (D-current)//(2*d)<=100*Q
    return branch


def recurrences():
    tested=0
    for d in range(1,400):
        for g in (d,2*d):
            seen={pow(2,j,g) for j in range(20,20+g)}
            for base in (170,9653):
                found={pow(2,j,g) for j in range(base,base+g)}
                assert seen==found
                tested+=len(seen)
    return tested


if __name__=='__main__':
    print("generator families",coretest())
    cases=[0,0,0]
    for d in range(2,400):
        for g in [d,2*d]:
            for _ in range(40):
                cases[trial(d,g)]+=1
    assert min(cases)>0
    print("coherent, through-toggle, tree-toggle",*cases)
    print("recurrent power residues",recurrences())
