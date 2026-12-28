"""Adversarial arithmetic, using compressed intervals rather than point arrays."""
from hole_screen import Data, menu, add, shift, power_hit, excess, screen
from random import Random


def check():
    r=Random(52423)
    for i in range(2000):
        A={n for n in range(2,90) if r.randrange(5)==0}
        B={n for n in range(1,80) if r.randrange(4)==0}
        if not A or not B:
            continue
        X=menu(*((x,x) for x in A))
        Y=menu(*((y,y) for y in B))
        Z=add(X,Y)
        want={a+b for a in A for b in B}
        assert Z==menu(*((x,x) for x in want))
        assert power_hit(Z)==min((x for x in want if x>=4 and x&(x-1)==0),default=None)
        assert excess(Z)==max(b-2*a for a,b in Z)
    # Purely illustrative numbers. This is NOT an empty regional round.
    C=Data(s=12,B=60*128**5)
    print('hypothetical s,B,delta,J,H',C.s,C.B,C.delta,C.J,C.H)
    # The charged spectrum of the one-hole relaxation in one_hole_obstruction.
    A=[]
    for j in (49,50):
        K=1<<j
        X=menu((28*K+1,40*K+1),(40*K+3,58*K+1))
        assert not C.regular(X)
        assert power_hit(shift(X,1))
        A.append(X)
    ans=screen(C,A)
    print('one-hole arithmetic',ans)
    assert ans['arithmetic_acceptance']
    # Add a second hole at distance two. The step-two envelope can now fail.
    K=1<<49
    X=menu((28*K+1,40*K+1),(40*K+3,40*K+3),(40*K+5,58*K+1))
    reject=screen(C,A+[X])
    print('two holes at distance two',reject)
    assert reject['first_error'][0][0]=='two'


if __name__=='__main__':
    check()
