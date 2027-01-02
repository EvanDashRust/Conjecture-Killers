"""Finite spacing and charged-cover estimates for the short-link count.

The synthetic anchors check the discrete bounds. Ambient bisection and
the existence of the charged exits are hypotheses, not simulated.
"""
from random import Random


def unions(points,r):
    right=None
    total=0
    for x in sorted(points):
        total+=max(0,x+r-max(x-r-1,right if right is not None else x-r-1))
        right=x+r
    return total


def spaced(points,r):
    keep=[]
    for x in sorted(points):
        if not keep or keep[-1]+2*r<x:
            keep.append(x)
    assert unions(points,r)<=len(keep)*(6*r+1)
    return keep


def step(rng,r,D):
    R=9*r
    x,y=rng.randrange(-r,1),rng.randrange(-r,1)
    anchor=(x,y)
    pairs=[anchor]
    # An exceptionally long step can have thin coverage away from
    # its two tips. Include repeated true coordinate errors.
    while x<anchor[0]+R or y<anchor[1]+R:
        if len(pairs)>1000:raise AssertionError
        if rng.randrange(2):
            x+=rng.choice((0,1,r,4*r,100*r))
        else:
            y+=rng.choice((0,1,r,4*r,100*r))
        pairs.append((x,y))
    actual=[]
    for x,y in pairs:
        a=x+rng.randint(-2*r,2*r)
        b=y+rng.randint(-2*r,2*r)
        actual.append((a,b))
    for axis in (0,1):
        initial=[actual[i][axis] for i,z in enumerate(pairs[:-1])
                 if z[axis]<=anchor[axis]+R]
        assert unions(initial,r)<=R+6*r+1
        targets={}
        for pair,true in zip(pairs[:-1],actual[:-1]):
            if pair[axis]<=anchor[axis]+R: continue
            assert pair[1-axis]<anchor[1-axis]+R
            targets.setdefault(true[1-axis],[]).append(true[axis])
        bound=0
        assert len(targets)<=R+4*r+1
        for stars in targets.values():
            keep=spaced(stars,r)
            bound+=len(keep)*(6*r+1)
            D=max(D,len(keep))

        bound+=R+8*r+2
        assert unions([z[axis] for z in actual],r)<=bound
        assert bound<=(R+4*r+1)*D*(6*r+1)+R+8*r+2
    return len(pairs)


def centers(rng,r,D,b):
    count=0
    for source in range(b):
        for dest in range(b):
            if source==dest:continue
            # Centers of this particular pair only.
            left=[rng.randrange(10000) for i in range(3)]
            right=[rng.randrange(10000) for i in range(4)]
            offers=[]
            for x in left:
                offers+=list(range(x-5*r,x+5*r+1))
            targets=set(y+i for y in right for i in range(-5*r,5*r+1))
            for y in targets:
                choices=[]
                for _ in range(D):
                    c=rng.randrange(10000)
                    choices+=list(range(c,c+r+1))
                assert len(spaced(choices,r))<=D
                offers+=choices
            keep=spaced(offers,r)
            assert len(keep)<=6*len(left)+D*len(targets)
            count+=len(keep)
    return count


if __name__=="__main__":
    rng=Random(32317)
    length=0
    for _ in range(2000):
        length+=step(rng,rng.randrange(1,32),1)
    print("synthetic steps and records",2000,length)
    print("spaced pair-specific charges",
          sum(centers(rng,r,5,5) for r in (1,2,4,8)))
