"""A regular three-by-three permutation core and an odd voltage killing all square-sector dyadics."""

from itertools import permutations, product


def kernel(matrix):
    width = len(matrix)
    rows = matrix.copy()
    pivots = []
    for j in range(width):
        i = next((i for i in range(len(pivots),width) if rows[i] >> j & 1),None)
        if i is None: continue
        p = len(pivots); pivots.append(j)
        rows[p],rows[i] = rows[i],rows[p]
        for k in range(width):
            if k!=p and rows[k] >> j & 1: rows[k] ^= rows[p]
    free = set(range(width))-set(pivots)
    return [(1 << j) | sum((rows[k] >> j & 1) << p for k,p in enumerate(pivots)) for j in sorted(free)]


def model(s, square, modulus=1):
    identity = tuple(range(s))
    block = [[identity]*3, [identity,square[0],square[1]], [identity,square[2],square[3]]]
    rows=[]
    for i in range(3):
        for w in range(s):
            for k in range(modulus):
                rows.append(sum(1<<((s*j+block[i][j][w])*modulus+(k+i*j)%modulus) for j in range(3)))
    return rows


def transpose(rows):
    return [sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(len(rows))]


def colorful(basis,s):
    mask=(1<<s)-1
    return next((w for w in basis if all(((w>>(s*i))&mask) not in (0,mask) for i in range(3))),None)


def mul(a,b):
    out=0
    while b:
        if b&1:out^=a
        a<<=1;b>>=1
    return out


def rem(a,b):
    while a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
    return a


def main():
    square=((0,2,1),(1,0,2),(1,2,0),(2,1,0));s=3
    block=[[(0,1,2)]*3,[(0,1,2),*square[:2]],[(0,1,2),*square[2:]]]
    rows=model(s,square);a,b=kernel(rows),kernel(transpose(rows))
    assert len(a)==len(b)==3 and (colorful(a,s),colorful(b,s))==(202,153)
    det=[0]
    def visit(q, used, exponent):
        if q==9:
            det[0]^=1<<exponent;return
        i,u=divmod(q,3)
        for j in range(3):
            v=3*j+block[i][j][u]
            if not used>>v&1:visit(q+1,used|1<<v,exponent+i*j)
    visit(0,0,0)
    irred=1+(1<<6)+(1<<7)
    assert all(rem(irred,b) for b in range(2,16))
    pol=mul(1<<3,irred)
    for _ in range(5):pol=mul(pol,3)
    assert pol==det[0]
    cycle=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,2,1,2),(0,2,1,-2),
           (1,0,1,-2),(0,1,1,-2),(1,2,0,0)]
    dimer=[((0,0,0,0),(1,0,0,0)),((0,0,1,0),(1,0,1,0)),((0,1,0,0),(1,1,0,1))]
    edges=set()
    for x,y in zip(cycle,cycle[1:]+cycle[:1]):
        if x[0]:x,y=y,x
        _,i,u,h=x;_,j,v,k=y
        assert block[i][j][u]==v and h+i*j==k
        edges.add((x,y))
    assert len({v[:3] for v in cycle})==8 and len(edges.intersection(dimer))==1
    def label(v):
        side,i,u,k=v
        return (1,5,4)[i] ^ (3*(([153,202][side]>>(3*i+u))&1))
    assert [tuple(label(v) for v in e) for e in dimer]==[(2,1),(1,2),(6,6)]
    print('right/left labels',colorful(a,s),colorful(b,s),'det exponents',
          [i for i in range(16) if pol>>i&1], 'known C8 and its charged edge verified')
    for p in [3,5,7,11,13]:
        assert len(kernel(model(s,square,p)))==3
    print('sample odd-prime coranks verified')


if __name__=='__main__':
    main()
