"""Endpoint parity and local trace checks. All prices here are synthetic."""
from itertools import combinations, product
from math import gcd
from random import Random

def tags():
    # Every pair with equal tags in sample packets.  A short type has q=0.
    classes=(0,1024,2048,4096)
    tested=0
    for a,b in combinations(range(0,28),2):
        for q in classes:
            costs=range(1,19) if not q else range(q-257,q-89)
            for x in costs:
                for y in costs:
                    if (x+a-y-b)%2:continue
                    base=x+y+b-a
                    assert base%2==0
                    if q:
                        gain=2*q-base
                        assert gain==(q-x)+(q-y)-(b-a)
                        assert 128<=gain<=514 and gain%2==0
                    else:
                        assert 128<=256-base<=514 and (256-base)%2==0
                    tested+=1
    print("matched endpoint phases",tested)

def traces():
    rng=Random(64503)
    history=0
    for _ in range(60):
        # Relative B coordinates run down in rail order.
        x=sorted(rng.sample(range(80),10))
        y=sorted(rng.sample(range(200,280),10),reverse=True)
        options=[]
        for i in range(10):
            full=rng.randrange(40,72)
            small=rng.randrange(2,30)
            options.append((full,small,small+rng.choice([1,2])))
        sums={0}
        for i in [1,3,5,7]:
            delta=y[i]-y[i+1]-(x[i+1]-x[i])
            gains={0}|{p+q+delta for p in options[i] for q in options[i+1]}
            assert gcd(*gains) in (1,2)
            sums={s+g for s in sums for g in gains}
        direct=set()
        for choices in product(range(10),repeat=4):
            length=x[9]-x[0]
            used=set()
            for i,c in zip([1,3,5,7],choices):
                if not c:continue
                u,v=divmod(c-1,3)
                length-=x[i+1]-x[i]
                length+=options[i][u]+y[i]-y[i+1]+options[i+1][v]
                assert used.isdisjoint((i,i+1))
                used.update((i,i+1))
            direct.add(length)
            history+=1
        assert direct=={s+x[9]-x[0] for s in sums}
    print("full or shorter adjustable routes on two rails",history)

if __name__=="__main__":
    assert __debug__
    tags()
    traces()
