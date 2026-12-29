"""Small arithmetic and chain checks for unrestricted_tiles.md."""
from itertools import product
from fractions import Fraction


def chains():
    n=0
    for size in range(1,14):
        for word in product('BX',repeat=size):
            b=word.count('B')  # bridges
            x=word.count('X')  # nonbridge blocks
            adj=sum(a==c=='B' for a,c in zip(word,word[1:]))
            z=2+max(0,x-1)+adj  # minimal arc-end, interior and joint charges
            assert x<=z+1 and b<=x+1+z
            assert b+2*x+z<=6*z
            n+=1
    return n


def donor():
    n=0
    for d,a in ((1,7),(3,15),(13,64)):
        R=Fraction(a,d+1)
        for V,S,D,E in product(range(8),range(0,150,3),range(12),[0,1,3,5,20]):
            if R*D>S/2:
                continue
            if S-D<2*E:
                assert S-R*D<=(R+1)*E
            else:
                left=S-E-R*(D+E)
                if left>(R-1)*V+3*a:
                    continue
            assert S/2<=S-R*D<=(R-1)*V+(R+1)*E+3*a
            n+=1
    return n


def shells():
    n=0
    for R,r,B,p in product((3,4,10), (10,1000,10**5,10**30),
                           (1,3,284,10**4),(10,100,10**10,10**40)):
        L=1+(2*p).bit_length()
        C4=16*(2*R-1)*(R-1)
        T=C4*B
        U=T
        tail=Fraction(0)
        # Use 2(R-1) r/U + 2(R+1)L on the normalized arithmetic test.
        while U<p:
            tail+=2*(R-1)*Fraction(r,U)+2*(R+1)*L
            U*=2
        assert B*tail<=4*(R-1)*Fraction(r,C4)+2*(R+1)*B*L**2
        assert (2*R-1)*4*(R-1)*Fraction(1,C4)<=Fraction(1,2)
        n+=1
    return n


if __name__=="__main__":
    print("Terminal chains through 13 blocks",chains())
    print("Trimmed and empty interval estimates",donor())
    print("Shell and absorption estimates",shells())
