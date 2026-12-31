"""Finite interval and reflection checks. No graph extraction is tested."""
from random import Random
from itertools import product
R=Random(620)
def verify(Q,x,r,y,s,w):
    assert x<y and max(r,s)<=2*Q-1-(y-x)
    true=(max(1-x,2*Q-s-y)<=Q-w<=min(r-x,2*Q-1-y))
    formula=(x+Q-r<=w<=y+s-Q)
    assert true and formula

def triple(Q,a,b,ra,rb,C):
    for j,(x,r) in enumerate(C):
        d=abs(C[(j+1)%3][0]-C[(j+2)%3][0])
        assert d>0
        verify(Q,a,ra,x,r,x-d)
        verify(Q,x,r,b,rb,x+d)
        verify(Q,a,ra,b,rb,x+d)
        assert Q-(x+d)+x==2*Q-x-(Q-(x-d))

counts=[0]*3
for P in (128,256,512,2048,65536):
    for _ in range(12000):
        # Low maximum. One centrally contained triple.
        X=R.randrange(-P,P)
        Y=X+P//8
        c=X+P//16
        tri=R.sample(range(c-P//64,c+P//64),3)
        def low():return R.randrange(P,P+P//2)
        triple(P,X,Y,low(),low(),[(x,low()) for x in tri])
        counts[0]+=1
        # High maximum. Use a narrow actual position window, no
        # assumption that the centers avoid either endpoint layer.
        H=1<<R.randrange(4,P.bit_length()-1)
        if H<16:continue
        def high():return 2*P-R.randrange(H,min(2*H,P//2+1))
        Y=X+H//4
        tri=R.sample(range(X+1,Y),3)
        triple(P,X,Y,high(),high(),[(x,high()) for x in tri])
        counts[1]+=1
        # Higher reflector. Choose the three centers in a doubling bin.
        left=X+2*H;right=X+P-2*H
        if right-left<32*H:continue
        size=8*H
        t=R.randrange(0,H)
        tri=[left+size+t+j*3*H for j in range(3)]
        if R.randrange(2):tri=[right+left-x for x in tri]
        triple(2*P,X,X+P,high(),high(),[(x,high()) for x in tri])
        counts[2]+=1
print("licensed triples low, narrow high, separated high",counts)
n=empty=0
for P in (4,8,16,32):
    for x,r,s in product(range(1,P),range(P,2*P),range(P,2*P)):
        for Q in (P,2*P):
            if max(r,s)>2*Q-1-x:continue
            v=max(1,2*Q-s-x)
            u=min(r,2*Q-1-x)
            assert (v,u)==(2*Q-s-x,r)
            empty+=int(v>u)
            assert list(range(v,u+1))==[Q-y for y in range(x+s-Q,Q-r-1,-1)]
            n+=1
print("exact ambient suffix tests, empty overlaps",n,empty)
print("PASS finite licenses and reflected coordinates only")
