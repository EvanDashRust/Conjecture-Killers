"""Exact sampling-law and local minor-color checks, no giant samples needed."""
from itertools import product
from collections import Counter
from random import Random
from math import comb

def sign(a,s):
    return 0 if a<2 else (1 if a<s+1 else -1)

def distribution(s,d,C):
    # At a zero position there are four ordered bit-pairs with weight 1,
    # at a fixed position two equal bit-pairs with weight 2(s-1).
    joint=Counter()
    first=Counter()
    second=Counter()
    for m,y,z in product(range(1<<d),repeat=3):
        if (y^z)&~m:
            continue
        wt=(2*(s-1))**(d-m.bit_count())
        joint[y,z]+=wt
        first[m,y]+=wt
        second[m,z]+=wt
    for (u,v),w in joint.items():
        assert w==(2*s-1)**(d-(u^v).bit_count())
        C["joint_laws"]+=1
    for (m,y),w in first.items():
        assert w==2**d*(s-1)**(d-m.bit_count())
        assert w==second[m,y]
        C["marginal_laws"]+=1
    assert sum(joint.values())==(4*s)**d

def color_test(rng,C):
    for _ in range(1000):
        d=15
        s=rng.randrange(3,9)
        r=rng.randrange(1,6)
        E=Counter()
        x=[sign(rng.randrange(2*s),s) for _ in range(d)]
        labels=[]
        for j in range(rng.randrange(2,30)):
            v=x[:]
            for i in rng.sample(range(d),rng.randrange(r+1)):
                v[i]=0 if x[i]!=0 else rng.choice((-1,1))
            assert sum((a==0)!=(b==0) for a,b in zip(v,x))<=r
            labels.append(v)
        z=labels[0]
        bad={i for i,(a,b) in enumerate(zip(x,z)) if not a and b}
        assert len(bad)<=r
        for i in range(d):
            if i in bad or z[i]==0:
                continue
            assert x[i]==z[i] and all(not w[i] or w[i]==x[i] for w in labels)
        C["local_colors"]+=1

def main():
    C=Counter()
    for s,d in product(range(2,9),range(1,6)):
        distribution(s,d,C)
    for s in (2,3,4,6,12,40):
        d=1<<(60*s)
        L=1<<(18*s)
        r=1<<(35*s)
        t=81**s
        assert L>t*t and r*(L+3)<d
        assert 40*d<r*r and 32*d*t<r*r
        assert 32*s*t<d
        assert 2*L<d
        C["scale_samples"]+=1
    color_test(Random(6402),C)
    for key in sorted(C):
        print(key,C[key])

if __name__=="__main__":
    main()
