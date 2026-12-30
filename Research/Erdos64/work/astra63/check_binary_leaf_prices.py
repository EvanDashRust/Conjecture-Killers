"""Finite local checks of binary_leaf_prices and first_mark_cycles."""
from fractions import Fraction
from itertools import product


def unaryblocks():
    # Fixed r: at level r+1, a unary vertex may be used by a path to a
    # selected leaf. Such unary vertices at r+1 may not be at distance
    # two or six. A unary parent at r+4 forces all grandchildren to branch.
    tested=0
    for root in range(1,7):
        for grandchildren in product(range(1,6),repeat=root):
            if root==1 and grandchildren[0]==1:
                continue
            mass=max(Fraction(1,root*z) for z in grandchildren)
            assert mass<=Fraction(1,2)
            assert (mass+(1-mass)/2)/2<=Fraction(3,8)
            tested+=1
    return tested


def disjoint_levels():
    tested=0
    for c in range(2,128):
        for k in range(4,14):
            r=(1<<k)-c
            if r<=0:continue
            assert 2*(r+c)==2**(k+1)
            assert 1+r+(c-1)==2**k
            assert 2*(r+1+c-1)==2**(k+1)
            assert r+4<(2<<(k))-c
            tested+=1
    return tested


def dummy():
    tested=0
    for k in range(38):
        for q in range(k+1):
            for j in range(1,31):
                lower=Fraction(j,j+q)*Fraction(1,2**(k-q))
                assert lower>=Fraction(1,2**k)
                tested+=1
    return tested


def residues():
    checked=0
    for i in (1,2,3):
        for c in range(1,245):
            eligible=(i%2==1 and c%4!=2) or (i==2 and c%2==0)
            assert eligible==any((a+b)%8==0 for a in (c-i,c+i) for b in (c-i,c+i))
            checked+=1
    return checked


if __name__=='__main__':
    print("unary descendant bounds:", unaryblocks())
    print("ancestor position identities:", disjoint_levels())
    print("dummy leaf induction checks:", dummy())
    print("four-step wire residues:", residues())
