"""Controls for the two separated test origins in square_root_runs.md."""
from itertools import product
from random import Random

def simple_changes():
    count=0
    for k in range(13):
        for steps in product((1,2),repeat=k):
            choices=1
            for a in steps: choices |= choices << a
            for d in range(0,k+1,2):
                assert choices>>d & 1
                count+=1
    return count

def powers():
    counts=[0,0,0]
    for p,q in product([1<<i for i in range(2,14)],[1<<j for j in range(1,14)]):
        gap=p-q-1
        assert gap%2
        w=abs(gap)+p+q+1
        if gap>0:
            assert w==2*p
            counts[0]+=1
        elif gap<=-2:
            assert w-2==2*q and abs(gap)>=q//2
            counts[1]+=1
    for q,r in product([1<<j for j in range(1,14)],repeat=2):
        if q>r:
            assert q-r+q+1+r+1-2==2*q
            counts[2]+=1
    return tuple(counts)

def central():
    count=0
    for k in range(7,17):
        S=1<<k
        for j in range(2,k-2):
            p=1<<j
            for a in range(1,min(100,S//4)):
                for ones in range(a+3):
                    sig=a%2
                    twos=a+2-ones
                    width=ones+2*twos
                    # Reachability of the two reductions by actual subsets.
                    for sign in (1,-1):
                        red=a+sign*sig
                        assert 0<=red<=width and red%2==0
                        m=min(red//2,twos)
                        assert red-2*m<=ones
                        distance=S+sign*sig-p
                        assert 2*distance>S and distance+p+a-red==S
                        count+=1
    return count

def bins():
    rng=Random(618)
    tested=lost=0
    for _ in range(140):
        groups=[]; stops=[]
        x=0
        for h in range(100):
            length=rng.randrange(1,21)
            row=list(range(x,x+2*length,2))
            groups.append(row);x+=2*length
            for t in range(1+rng.randrange(3)):
                z=x+rng.randrange(1,9)
                stops.append((x,z));x=z
        for V in range(1,7):
            Y=rng.randrange(2,15);D=400
            p={}
            for row in groups:
                if len(row)>Y:continue
                for x in row:
                    z=x//D
                    p.setdefault(z,[]).append(x)
            for z,xs in p.items():
                a=z*D;b=a+D
                segs=[(i,j) for i,j in stops if a<i<j<b]
                failed=[x for x in xs if min(sum(j<x for _,j in segs),
                                               sum(i>x for i,_ in segs))<V+2]
                assert len(failed)<=2*(V+4)*Y
                # Omitted holes and coincidences at positions surviving this test.
                good=set(xs)-set(failed)
                assert len({x+rng.randrange(2) for x in good})==len(good)
                tested+=len(xs);lost+=len(failed)
    return (tested,lost)

print("subset reductions",simple_changes())
print("earlier and later signs, repeated Q images",powers())
print("two middle positions with corrected cost",central())
print("tested origins and bin exceptions",bins())
print("PASS finite arithmetic controls only")
