"""Exact finite propagation for the decorated subdivision test.

No dominance pruning in the default enumeration. Optional general girth
test runs the larger height-eight calculation as well. The binary mask
operation is checked against literal distances for all 32768 masks.
"""
from functools import cache
from itertools import combinations_with_replacement, product
from argparse import ArgumentParser

LIM=14
CAP=(1<<(LIM+1))-1
BANNED=(2,6,14)
EMPTY=(0,False,False)
LEAF=(1,True,False)


@cache
def forbidden(m):
    r=int(f'{m:015b}'[::-1],2)
    return r | (r>>8) | (r>>12)


def one(d,w,t):
    # One child. W at the parent would violate adjacency or give
    # its child a third W neighbor. Value of d at the new root.
    m,a,b=t
    if w and (a or b):
        return None
    z=(m<<1)&CAP
    if d and z & forbidden(1):
        return None
    return z|d,w,False


def two(left,right):
    # New parent unmarked, two children.
    l=(left[0]<<1)&CAP
    r=(right[0]<<1)&CAP
    if forbidden(l)&r:
        return None
    return l|r,False,left[1] and right[1]


def pairs(xs):
    return {two(i,j) for i,j in combinations_with_replacement(xs,2)}-{None}


def up(xs):
    return {one(d,1-d,t) for d in (0,1) for t in xs}-{None}


def fixed():
    h={LEAF}
    for _ in range(11):
        n=h|up(h)|pairs(h)
        if h==n:
            return h
        h=n
    raise AssertionError("hanger states not closed")


def step(xs,h):
    return (up(xs)|{two(t,j) for t in xs for j in h})-{None}


def propagate(lengths,height,h):
    S={EMPTY}
    count=[]
    for depth in range(1,height+1):
        E=set()
        U=S
        for n in range(2,18):
            U=step(U,h)
            if n in lengths:
                E |= U
            if not U:
                break
        S=pairs(E)
        count.append((len(E),len(S)))
        if not S:
            break
    print("prices",sorted(lengths),"edge and root counts",count)
    assert not S


def cycles():
    # Distinguish a point of entry. Only its antipode may use
    # an unresolved decoration. Drop that position entirely.
    tests=0
    for parts in [(3,3,3),(3,3,6),(3,3,3,3)]:
        n=sum(parts)
        branch={sum(parts[:j]) for j in range(len(parts))}
        for i in branch:
            interior=[k for k in range(n) if k not in branch and 2*((k-i)%n)!=n]
            for labels in product("DW",repeat=len(interior)):
                kind=dict(zip(interior,labels))
                tests+=1
                if any(kind.get((x+1)%n)==kind[x]=='W' for x in kind):
                    continue
                if any(kind.get((x+d)%n)==kind[x]=='D' for x in kind for d in (2,6)):
                    continue
                raise AssertionError((parts,i,kind))
    print("short cyclic assignments",tests,"survivors 0")


def main(all_lengths):
    assert __debug__
    for a in range(1<<15):
        literal=sum(1<<j for j in range(15)
                    if any(d>=j and a&(1<<(d-j)) for d in BANNED))
        assert literal==forbidden(a)
    print("literal distance masks",len(range(1<<15)))
    cycles()
    h=fixed()
    assert len(h)==13
    print("hanger states",len(h))
    s={EMPTY}
    sizes=[1]
    for _ in range(17):
        s=step(s,h)
        sizes.append(len(s))
    print("open strand states",sizes)
    assert sizes[-2]>0 and sizes[-1]==0
    for prime in (3,5,7,11,13,17):
        propagate(set(range(prime,18,prime)),5,h)
    if all_lengths:
        propagate(set(range(2,18)),8,h)
    print("PASS. Finite propagation only.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    parser=ArgumentParser()
    parser.add_argument('--all-lengths',action='store_true')
    main(parser.parse_args().all_lengths)
