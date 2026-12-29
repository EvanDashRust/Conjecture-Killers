"""Local arithmetic and separation checks for repeated and unbounded tips."""
from itertools import product


def binary(n):
    return n>0 and not (n & (n-1))


def separation():
    count=0
    for flip in (False,True):
        triple=[(0,1,2),(1,2,2),(2,0,1)]
        if flip:
            triple=[(y,x,w) for x,y,w in triple]
        for x,y,c in product(range(-10,13),range(-10,13),(1,2,4,8,16,32)):
            if (x<=0 and y<=0) or (x>=2 and y>=2):
                continue
            if (x,y,c) in triple:
                continue
            count+=1
            fail=False
            for u,v,b in triple:
                dx,dy=abs(x-u),abs(y-v)
                if binary(dx+dy+b+c):
                    fail=True
                if (x-u)*(y-v)<0:
                    if max(dx,dy)>3 or dx+dy!=b+c:
                        fail=True
            assert fail
    print("extra contacts excluded",count)


def colors(H):
    h=2*H
    choices=[1<<i for i in range(H.bit_length()-1)]
    recovered={}
    def dfs(i,labels,L,R):
        if i<H:
            for x,q in product((i,i+H),choices):
                a,b=(x-q)%h,(x+q)%h
                if a in L or a in R or b in L or b in R:
                    continue
                if any(binary(((x-y)%h)+r+q) or binary(((y-x)%h)+r+q)
                       for y,r in labels):
                    continue
                dfs(i+1,labels+[(x,q)],L|{a},R|{b})
            return
        expect=sorted(labels)
        assert recovered.setdefault(tuple(sorted(L)),expect)==expect
        pairs=[]
        for q in reversed(choices):
            now=[x for x in L if (x+2*q)%h in R]
            for x in now:
                L=L-{x}
                R=R-{(x+2*q)%h}
                pairs.append(((x+q)%h,q))
        assert not L and not R and sorted(pairs)==expect
        free=set(range(h))-{x for x,q in labels}
        for x,y in product(free,repeat=2):
            if (x-y)%H==0:
                assert (x-y)%h==0
    dfs(0,[],set(),set())
    assert recovered
    print("half-modulus",H,"admissible saturated colorings",len(recovered))


def packets():
    count=0
    for H in (1,2,4,8,16):
        for x,y in product(range(5),repeat=2):
            f=x+y+2*H
            s=y-x+H
            for a in (H,3*H,5*H):
                if a!=H:
                    assert (8*H-a) in (3*H,5*H)
                assert (f+a-2*x-s)%(2*H)==0
                assert (f-a-2*x-s)%(2*H)==0
                count+=1
    print("scaled packet labels",count)


if __name__=="__main__":
    assert __debug__
    separation()
    packets()
    for H in (2,4,8):
        colors(H)
