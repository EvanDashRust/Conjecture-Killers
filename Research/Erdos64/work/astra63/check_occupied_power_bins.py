"""Finite order and sampling controls for occupied_power_bins.md."""
from itertools import combinations, product
from math import comb
from fractions import Fraction

def sorted_hulls():
    tested=0
    for n in range(5,11):
        sets=list(combinations(range(n),5))
        for first,second in product(sets,repeat=2):
            tested+=1
            if first[2]>second[2]:
                continue
            witness=first[:2]+second[-2:]
            assert tuple(sorted(set(witness)))==witness
            for p in range(0,8,2):
                matching=[5,4,7,6,1,0,3,2]
                m=[(matching[(x+p)%8]-p)%8 for x in range(8)]
                seq=[0]
                for _ in range(3):
                    a=m[seq[-1]]
                    b=a+1 if a%2 else a-1
                    seq.extend([a,b])
                seq.append(m[seq[-1]])
                assert seq[-1]==7 and sorted(seq)==list(range(8))
    return tested

def sampling():
    count=0
    for B in range(2,15):
        for k in range(1,6):
            s=B*(2**k)
            p=Fraction(B,s)
            for d in (s,2*s-1):
                # Conditioned on one neighbor, among d total.
                surv=sum(comb(d-1,j)*p**j*(1-p)**(d-1-j)
                         for j in range(min(4*B,d)))
                assert surv>=Fraction(1,4)
                count+=1
    return count

def connector():
    tests=0
    for s in range(3,21):
        for prefix in range(2,s+1):
            for a in range(1,prefix):
                for cross in range(1,s-a):
                    for start in range(1,s-a-cross+1):
                        Q=5*s
                        tail=Q-prefix-start
                        cost=a+cross+tail
                        assert cost>=Q-2*s
                        tests+=1
    return tests

if __name__=="__main__":
    print("ordered receiver hull pairs:",sorted_hulls())
    print("conditional survival probabilities:",sampling())
    print("pruning and reconnecting an extra contact:",connector())
