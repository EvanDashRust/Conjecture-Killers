"""Checks on finite ordered traversals. Only the identities and reductions in
prefix_ear_transfer.md are tested; the large graph assumptions are external."""
from itertools import permutations
from random import Random

def test(seq, charges):
    def score(a,b):
        return sum(charges[a:b])
    n=len(seq)
    assert min(seq)==seq[0] and max(seq)==seq[-1]
    lo=0;hi=n-1
    total=score(lo,hi)
    t=max(1,total//3)
    if max(charges)*2>t:t=2*max(charges)
    if t>total:return 0
    count=0
    while score(lo,hi)>t:
        assert hi-lo>=3
        inside=range(lo+1,hi)
        if seq[lo]<seq[hi]:
            i=min(inside,key=seq.__getitem__);j=max(inside,key=seq.__getitem__)
        else:
            i=max(inside,key=seq.__getitem__);j=min(inside,key=seq.__getitem__)
        choices=[(lo,j),(i,hi),(min(i,j),max(i,j))]
        assert set().union(*(set(range(a,b)) for a,b in choices))==set(range(lo,hi))
        for a,b in choices:
            inner=seq[a:b+1]
            assert {min(inner),max(inner)}=={seq[a],seq[b]}
            assert b-a<hi-lo
        val,a,b=max((score(a,b),a,b) for a,b in choices)
        assert score(lo,hi)<=3*val
        lo,hi=a,b;count+=1
    assert t<=3*score(lo,hi)<=3*t
    return count

def main():
    cnt=steps=0
    for n in range(5,11):
        for perm in permutations(range(1,n-1)):
            steps+=test((0,)+perm+(n-1,),[1]*(n-1))
            cnt+=1
    print("Unweighted words and verified reductions:", cnt,steps)
    rng=Random(622); steps=0
    for _ in range(20000):
        n=rng.randrange(12,100)
        order=[0]+rng.sample(range(1,n-1),n-2)+[n-1]
        weights=[rng.choice((0,0,1,rng.randrange(1,50))) for _ in range(n-1)]
        steps+=test(order,weights)
    print("Weighted words and verified reductions:",20000,steps)
    print("PASS")

if __name__=="__main__":
    main()
