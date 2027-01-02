"""Test simultaneous rectangles after matching expansion and shared-name trials."""
from itertools import combinations,product
from fractions import Fraction as F
from random import Random


def run(rng):
    n=rng.randint(4,10)
    names=set(range(n))
    blocks=[]
    matched={}
    full=set()
    for _ in range(42):
        size=rng.randint(1,n//2)
        v=rng.sample(range(n),size+rng.randint(1,n-size))
        a,b=set(v[:size]),set(v[size:])
        pairs=set(product(a,b))
        if full&pairs:
            continue
        full.update(pairs)
        for e in zip(sorted(a),sorted(b)):
            assert e not in matched
            matched[e]=len(blocks)
        blocks.append((a,b))
    assert len(matched)==sum(min(len(a),len(b)) for a,b in blocks)
    assert len(full)==sum(len(a)*len(b) for a,b in blocks)<=n*(n-1)
    r=0
    for i,j in combinations(names,2):
        common=[z for z in names if (i,z) in matched and (j,z) in matched]
        for x,y in combinations(common,2):
            assert len({matched[t] for t in product([i,j],[x,y])})==4
            r+=1
    return len(blocks),len(matched),r


def trial(rng):
    n=7
    p=[F(rng.randrange(5),4) for _ in range(n)]
    a,b=set(),set()
    for i in range(n):
        side=rng.randrange(3)
        if side==0:
            a.add(i)
        if side==1:
            b.add(i)
    def miss(s):
        ans=F(1)
        for i in s:
            ans*=1-p[i]
        return ans
    actual=F(0)
    for bits in product([0,1],repeat=n):
        chosen={i for i,q in enumerate(bits) if q}
        if chosen&a and chosen&b:
            term=F(1)
            for i,q in enumerate(bits):
                term*=p[i] if q else 1-p[i]
            actual+=term
    assert actual==(1-miss(a))*(1-miss(b))


if __name__=="__main__":
    rng=Random(641502)
    scores=[run(rng) for _ in range(1000)]
    print("positions, matched pairs, rectangles",list(map(sum,zip(*scores))))
    for _ in range(200):
        trial(rng)
    print("exact probability cases",200)
