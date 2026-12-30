"""Finite geometry/arithmetic tests for long_span_activation.md."""
from itertools import permutations
from math import gcd
from random import Random

def check_gains():
    count=0
    for p in (1,2,4,8):
        for order in permutations(range(5)):
            a=[3+2*p*i*(i+1) for i in range(5)]
            b=[7+2*p*order[i]**2 for i in range(5)]
            gains=[2*p+abs(b[i]-b[j])-abs(a[i]-a[j])
                   for i in range(5) for j in range(i)]
            assert gcd(*gains)==2*p
            count+=1
    return count

def prices(rng):
    count=0
    for p in (1,2,4,8,16,32):
        # Give each endpoint every residue with arbitrary representative.
        end=[i+2*p*rng.randrange(3,10000) for i in range(2*p)]
        bound=max(end)
        for sign in (1,-1):
            for _ in range(2000):
                target=1<<rng.randrange(40,60)
                child=target//(1<<14)
                distance=target-sign*rng.randrange(child+1,3*child)
                left=rng.choice(end)
                right=end[(target-distance-left)%(2*p)]
                a=sign*(target-distance-left-right)//(2*p)
                assert a>0 and distance+left+right+sign*2*p*a==target
                assert child-2*bound<=2*p*a<=3*child+2*bound
                count+=1
    return count

def common(rng):
    count=0
    for P in (32,64,128):
        for _ in range(100):
            n=rng.randrange(20,100)
            tickets=[rng.sample(range(1,2*P+1),P//8) for i in range(n)]
            retained=max(sum(t in l for l in tickets) for t in range(1,2*P+1))
            assert retained*16>=n
            count+=1
    return count

if __name__=="__main__":
    rng=Random(120519)
    print('five-rung gcd patterns:',check_gains())
    print('signed closing arcs:',prices(rng))
    print('common-price checks:',common(rng))
