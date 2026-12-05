"""A two-spectrum obstacle for arbitrary multiplicities of calibrated raw rings.

Bit k denotes an actually listed integer arm length k, not a graph path certificate.
"""
from itertools import product

SMALL = ((59,59),(75,75),(79,92),(95,112),(127,130))
LARGE = ((1019,1021),(1027,1779),(1791,1797),(1969,1969),(1985,1985),
         (1989,2002),(2005,2032),(2047,2050))


def expand(intervals):
    return tuple(v for a,b in intervals for v in range(a,b+1))


def extend(previous, values):
    out=0
    for v in values:
        out|=previous<<v
    return out


def has_interval(s,lo,hi):
    mask=(1<<(hi-lo+1))-1
    return ((s>>lo)&mask)==mask


def menus(r):
    for t in range(r+1):
        yield (-r-t,)
    yield (1-r,)
    for t in range(r):
        for lo,hi in ((2,3),(4,7),(6,15)):
            yield tuple(range(lo-r-t,hi-r-t+1))


def power_at(s,offset):
    n=s.bit_length()-1+offset
    d=4
    while d<=n:
        if d>=offset and (s>>(d-offset))&1:
            return True
        d*=2
    return False


def main():
    p,q=expand(SMALL),expand(LARGE)
    pp=extend(extend(1,p),p)
    qq=extend(extend(1,q),q)
    ppqq=extend(extend(pp,q),q)
    for spectrum, turns in ((pp,(4,5)),(qq,(3,4,5)),(ppqq,(5,6))):
        assert not any(power_at(spectrum,h) for h in turns)
    print("All two- and four-arm physical cycles through the specified U are excluded")
    big=1
    count=0
    for n in range(22):
        current=big
        for m in range(22-n):
            r=m+n
            if r:
                for opts in menus(r):
                    assert any(power_at(current,h) for h in opts),(m,n,opts)
                count+=1
            current=extend(current,p)
        big=extend(big,q)
    print(f"All {count} nonempty multiplicity pairs through 21 donors pass every closing test")
    for pool,k,low,high in ((p,16,980,2080),(q,7,7133,14350)):
        s=1
        for _ in range(k):
            s=extend(s,pool)
        assert has_interval(s,low,high)
        assert high==k*max(pool) and low<=k*min(pool)+36
        assert high-low>=max(max(p)-min(p),max(q)-min(q))-1
        print(f"{k} copies with minimum {min(pool)} cover [{low},{high}]")
    assert max(p)-2*min(p)==max(q)-2*min(q)==12
    assert 13*22-87>=0
    print("At 22 or more donors, interval padding forces a dyadic at each shift from -2r to 15-r")


if __name__=="__main__":
    main()
