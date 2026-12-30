"""Check the local connector costs and arithmetic in fan_failures.md."""
from itertools import product


def hits(a,b):
    return max(4,1<<(a-1).bit_length())<=b


def compare():
    n=0
    for e,f,h in product([0,1],[-1,0,1,2],[-1,0,1,2]):
        # -1 means the direct edge at that site.
        leads=[e,f,h]
        branches=[1+e, f if f>=0 else 1, 1+h if h>=0 else 2]
        outside=2
        loss=0
        for lead,k in zip(leads,branches):
            if lead<0:
                outside+=k-1
                loss+=k-1
            else:
                x=k//2
                y=k-x
                assert max(x,y)<=2
                loss+=int(x==2)+int(y==2)
                outside+=k-2
        assert loss<=1 and outside<=3
        n+=1
    print('triple connector patterns',n)


def intervals():
    n=0
    for a,b,j in product(range(1,301),range(1,301),[1,2]):
        start=a+b+j
        if not hits(start,2*start-j-2):
            q=start-1
            assert q&(q-1)==0
            assert (a+b)%2==j-1
            n+=1
    print('surviving low pairs checked for phase',n)
    n=0
    for p in range(3,400):
        for j in (1,2):
            for d in range(1,(p-1)//2+1):
                # Test all lows immediately above the forbidden range,
                # at the next powers and on both sides.
                choices=[p+3,2*p+4]
                for Q in (512,1024,2048):
                    choices.extend([Q-j-d,Q-j-d+1,Q-1,Q])
                for a in choices:
                    if a<=p+2:continue
                    assert any(hits(a+t+j,2*a-1+t+j) for t in (d,p))
                    n+=1
    print('two-extrema tests',n)


def arithmetic():
    n=0
    for t in range(128,20000):
        B=t//64
        R=2*B+4
        S=1<<(2*R).bit_length()
        assert 2*R<S<=4*R<=t//4
        assert (t-S)*40>=30*t
    for a,b in product([1<<j for j in range(10)],repeat=2):
        for gap in range(1,4097):
            if a==b+gap or -a==-b+gap or gap+b==-a+4096:
                price=a+b+gap
                assert price>=4 and not price&(price-1)
                n+=1
    print('spacings',20000-128,'literal image collisions',n)


if __name__=='__main__':
    compare()
    intervals()
    arithmetic()
