"""Finite arithmetic controls for upper_window.md. Standard library only."""
from itertools import combinations
from random import Random
from fractions import Fraction
from check_dyadic_slack_rank import rank,cycle_masks,power,union_list,val

def test(n,E,count):
    m=len(E); C=cycle_masks(n,E)
    if not C or any(c.bit_count()==power(c.bit_count()) for c in C):return
    r=rank(n,E,(1<<m)-1)
    M=sum(sum(v in e for e in E)//2 for v in range(n))
    tau=max(Fraction(c.bit_count(),power(c.bit_count())) for c in C)
    P=0; P_e=[0]*m
    W=union_list(C)
    for S,F in W:
        h=sum(2*c.bit_count()-power(c.bit_count()) for c in F)
        P^=1<<h
        for i in range(m):
            if (S>>i)&1:P_e[i]^=1<<h
    assert P&1 and val(P)>=r/tau and P.bit_length()-1<=(2-1/tau)*M
    assert (2*tau-1)*M>=r
    for Q in P_e:
        assert not Q&1
        assert val(Q)>=(r-1)/tau
        if Q:assert val(Q)%2==0
    count[0]+=1;count[1]+=len(W);count[2]+=m
    count[3]+=tau==Fraction(3,4)

if __name__=='__main__':
    counter=[0]*4
    for n in range(3,7):
        E=list(combinations(range(n),2))
        for M in range(1<<len(E)):
            test(n,[e for i,e in enumerate(E) if M>>i&1],counter)
    print("graphs through six, packings, marked edge tests, ratio 3/4",counter)
    rng=Random(22613)
    for n in range(7,14):
        E=list(combinations(range(n),2))
        for _ in range(100):
            test(n,rng.sample(E,rng.randint(n,n+4)),counter)
    print("combined",counter)
    for r in range(1,500):
        if r%3: continue
        a=4*r//3
        assert not a%2 and Fraction(4*(r-1),3)>a-2
    print("even rounding checked for r < 500")
