"""Relative-scale and microscopic probe controls. Standard Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

C=Counter()
rng=Random(3399)


def residues():
    for d in range(1,25):
        for h in range(min(d,9)):
            for _ in range(25):
                S=set(range(h+1))
                physical=set(S)
                charges=[]
                acts=list(range(1,2*d+1))
                rng.shuffle(acts)
                acts=acts[:rng.randrange(1,d+1)]
                while True:
                    remain=[a for a in acts if {(x+a)%d for x in S}-S]
                    if not remain:break
                    a=rng.choice(remain)
                    S |= {(x+a)%d for x in S}
                    physical |= {x+a for x in physical}
                    assert {x%d for x in physical}==S
                    charges.append(a)
                assert len(charges)<d
                if len(S)==d:
                    k=2*d*d+8
                    # Any integer between these extremes uses one
                    # attainable offset and a nonnegative primary index.
                    reps={x%d:x for x in physical}
                    for x in list(range(max(physical),max(physical)+d))+list(range(d*k-d,d*k+1)):
                        assert 0<=(x-reps[x%d])//d<=k
                    C['full residue coverage lifted to physical sums']+=1
                else:
                    stab=[a for a in range(d) if {(x+a)%d for x in S}==S]
                    e=gcd(d,*stab)
                    assert e>h+1 and all(a%e==0 for a in acts)
                    C['exact stabilization with a proper residue set']+=1


def scales():
    for lam in (F(1,4),F(1,10),F(1,100),F(1,10000)):
        beta=lam/1000
        for nu in (beta/20000,beta/10**7):
            theta=nu/10**9
            assert 20*beta+beta/50<21*beta
            assert 21*beta+2*nu<22*beta
            assert 22*beta+2*nu<30*beta<lam/2
            assert 96*beta+6*theta-lam< -beta
            assert 96*beta+6*theta+6*beta<1-beta
            assert 3*theta<beta/3
            assert theta*8<nu*F(5,100000)
            assert 4*theta+nu<beta/50
            C['relative probe and matching strict exponents']+=1


def central_constraints():
    # Every circuit price is the sum of the three changes obtained from
    # the complementary arcs at three contact points.
    for p in range(1,26):
        for delta in (1,2):
            for q,r in product(range(1,12),repeat=2):
                A=(p,q,r)
                B=(p+delta,q,r)
                a = [sum(A)-2*x for x in A]
                b = [sum(B)-2*x for x in B]
                assert sum(b)-sum(a)==delta
                C['six-choice signed variation identities']+=1


if __name__=='__main__':
    residues()
    scales()
    central_constraints()
    print('Relative probe controls')
    for k,v in sorted(C.items()):print(f'{k}  {v}')
    print('All assertions passed')
