"""Clock positions, corrections and doubled targets on literal outside joins."""
from collections import Counter
from random import Random
from math import gcd


stats=Counter()
rng=Random(701476)


def intervals():
    # First missing color at every seed, including an odd first selected depth.
    for step in range(1,35):
        for root in range(1,15):
            for i in range(20):
                for u in range(1,31):
                    a=root+i*step
                    mid=a+u*step
                    end=mid+u*step
                    c=1<<16
                    x=c-2*(mid-a)
                    y=c+2*(end-mid)
                    assert x>0 and x+y==2*c
                    stats["binary midpoint collisions"]+=1
    d=0
    for q in range(1,36):
        d=4**q*(4*d+16)
        assert d.bit_length()<=q*q+4*q+3
        stats["row thresholds"]+=1


def grid():
    for h in range(1,171):
        gcd2=gcd(2,h)
        ps={1}|{pow(2,j,h) for j in range(2,2*h+2)}
        rec={pow(2,i,h) for i in range(h,2*h)}
        for e in range(gcd2):
            progression={(e+2*i)%h for i in range(h)}
            for t in range(h):
                assert progression&{(p+t)%h for p in ps}
                stats["parity cosets"]+=1
                if h%4:
                    odd=h//gcd2
                    y=next(v for v in range(e,2*h,2) if (v+t)%odd==0)
                    assert all((2*(p+y+t))%h in rec for p in ps)
                    stats["translated hits"]+=1


def joined():
    for h in range(3,71):
        if h&(h-1)==0:
            continue
        for rep in range(15):
            # The two arm records below can only be used through their
            # own authentic end. An arbitrary desired approach is allowed.
            phi=[0,h//2] if h%2==0 else [0]
            a,b=[rng.randint(1,64) for _ in range(2)]
            d=1<<14
            alpha=rng.randrange(h)
            beta=(d-a-b-alpha)%h
            for same in [False,True]:
                # One label takes opposite or unrelated entries once each.
                # Two labels take the same entry on their respective two visits.
                choices=[(a,alpha),(b,beta)]
                if not same:
                    choices=[choices[0]]*2+[choices[1]]*2
                target=d if same else 2*d
                endpoints=[]
                fixed=[]
                for price,coord in choices:
                    pol=rng.choice(phi)
                    approach=h+(coord-pol)%h
                    fixed.extend([approach,price])
                    endpoints.append(pol)
                if not same:
                    fixed.append(h+(endpoints[1]+endpoints[2])%h)
                tail=target-sum(fixed)
                assert tail>0 and tail%h==(endpoints[-1]+endpoints[0])%h
                # Fill unit indices on each successive arc of the physical
                # cycle and verify that each actual label occurs only once.
                walk=[]
                cursor=0
                for j in range(0,len(choices),2):
                    x,y=choices[j],choices[j+1]
                    step=fixed[2*j]+x[0]
                    walk.extend(range(cursor,cursor+step))
                    cursor+=step
                    walk.append(-1-j//2)
                    step=y[0]+fixed[2*(j+1)]-1
                    walk.extend(range(cursor,cursor+step))
                    cursor+=step
                    if j==0 and not same:
                        walk.extend(range(cursor,cursor+fixed[-1]))
                        cursor+=fixed[-1]
                walk.extend(range(cursor,cursor+tail))
                assert len(set(walk))==len(walk)==target
                assert sum(x<0 for x in walk)==1+(not same)
                stats["single label" if same else "doubled target"]+=1


if __name__=="__main__":
    intervals()
    grid()
    joined()
    for x,y in sorted(stats.items()):
        print(x,y)
