"""A subcubic physical stress test. Many bivalents. No minimum-order claim.

Emit a literal graph as lines 'u v'. Ports are always 0 and 1.
"""
from argparse import ArgumentParser
from itertools import count
from pathlib import Path


def parameters(b,h):
    assert b>=128 and b&(b-1)==0 and h>=b and h&(h-1)==0
    q=64*h
    k=(q//b).bit_length()-1
    a,w=3*b//8,b//32
    assert q==b<<k and a-6>=2*(k+w)+w+5
    levels=[i for i in range(8,h+1,8) if i%b<=b//64]
    return q,k,a,w,levels


def emit(b,h,*,negative_control=False):
    q,k,a,w,levels=parameters(b,h)
    if negative_control:
        a=b//4
        assert a-6>=2*(k+w)+1
    ids=count(2)
    def new():
        return next(ids)
    def path(u,v,n):
        assert n>=1
        for _ in range(n-1):
            t=new()
            yield u,t
            u=t
        yield u,v
    def fixed(u,v,n):
        # An edge and an equal-length pair around a hexagon cost four.
        assert n>=1
        while n>4:
            x,y=new(),new()
            lead=2 if n%4==0 else 1
            yield from path(u,x,lead)
            yield from path(x,y,3)
            yield from path(x,y,3)
            u=y
            n-=lead+3
        yield from path(u,v,n)
    def options(u,v,d,changes):
        # Use a 5-cycle for a unit change and a single edge as the short arm for a large change.
        x=new()
        yield from fixed(u,x,d-2*len(changes)-changes.count(1))
        for i,diff in enumerate(changes):
            y=new()
            base=2 if diff==1 else 1
            yield from path(x,y,base)
            yield from fixed(x,y,base+diff)
            x=new() if i+1<len(changes) else v
            yield y,x
    def high(u,v,c):
        yield from options(u,v,c,[1]*4)
    def low(u,v,discount):
        yield from options(u,v,a-discount,[1]*w+[b<<i for i in range(k)])
    def body(u,v,i):
        if i<0:
            yield from low(u,v,0)
            yield from high(u,v,q-2)
            return
        gap=levels[i]-(levels[i-1] if i else 0)
        assert gap>=8
        for P in (q//2,q):
            c,d,e,f,g,h1,l,r=[new() for _ in range(8)]
            yield u,c
            yield d,v
            # C has one high alternative and two leads into D.
            yield from high(c,d,P-4)
            yield c,e
            yield f,d
            # D has a series continuation and a branch through E.
            yield e,g
            yield h1,f
            yield from low(g,h1,6)
            yield from high(g,h1,q//4-4)
            yield from fixed(e,l,gap-2)
            yield from fixed(r,f,gap-2)
            yield from body(l,r,i-1)
    yield from body(0,1,len(levels)-1)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("edgefile",type=Path)
    p.add_argument("--period",type=int,default=128)
    p.add_argument("--height",type=int,default=256)
    args=p.parse_args()
    with args.edgefile.open("x",encoding="ascii",newline="\n") as output:
        for u,v in emit(args.period,args.height):
            output.write(f"{u} {v}\n")


if __name__=="__main__":
    main()
