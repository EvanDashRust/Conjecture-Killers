"""Exact rational certificate for cone_capacity.md. No external dependencies."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

T = [Q(i,10) for i in (0,3,4,5,6,7,8,9,10)]
V = [Q(i,1000) for i in (684,247,193,149,112,79,51,25,0)]
UNIT = 10**18


def h(x):
    if x>=1:
        return Q(0)
    assert 0<=x
    for i,b in enumerate(T[1:]):
        if x<=b:
            return V[i]+(x-T[i])*(V[i+1]-V[i])/(b-T[i])
    assert False


@cache
def small_log(v):
    # Return lower and upper bounds, scaled by UNIT.
    assert 1 <= v <= 2
    q = (v-1)/(v+1)
    # ln(v) = 2 sum_(j>=0) q^(2j+1)/(2j+1).
    # Omitted scaled tail < 3*UNIT/3^51 < 1.
    n,d = q.numerator, q.denominator
    lo=0
    for k in range(1,50,2):
        lo += (2*UNIT*n**k)//(k*d**k)
    return lo, lo+26


@cache
def lg(v):
    assert v>0
    k=v.numerator.bit_length()-v.denominator.bit_length()
    if v<Q(2)**k:
        k-=1
    a,b=small_log(v/Q(2)**k)
    c,d=small_log(Q(2))
    return a+min(k*c,k*d), b+max(k*c,k*d)


def maximum_log(terms):
    acc=Q(0)
    for u,x in terms:
        if u:
            a,b=lg(x)
            acc+=max(u*a,u*b)
    return acc / UNIT


def corner(r, x, y, u):
    # u=None uses the global convex upper bound F0.
    # At 0 or 2r F0=0; the tangent at u=3 also vanishes there
    # whenever used at these boundary points.
    g=x+y
    assert 0<=r<=1 and 0<=x and 0<=y and g<=2*r
    if g==2*r:
        assert u is None or (u==3 and r==1)
        return True
    right=h(x)-h(x+r)+r*h(y/r)
    # F0=(2r-g) ln2+(r+g)H+r ln r +g ln g -(r+g)ln(r+g)
    # with H=ln 3-(2/3)ln 2. Use convexity to bound by
    # subtracting a tangent of the perspective penalty at u.
    l2=2*r-g
    H=r+g
    terms=[(r,r),(g,g),(-r-g,r+g)]
    if u is not None:
        assert 0<u<=3
        l2-=2*r
        H+=1+g
        terms.extend([(r,(1+u)/2),(-1-g,2*u/(1+u))])
    terms.extend([(l2-Q(2,3)*H,Q(2)),(H,Q(3))])
    return maximum_log(terms) <= right


def at(r,p):
    a,b,c,d=p
    return r,a+b*r,c+d*r


pieces=0
maximum_depth=0


def certify(lo,hi,p,depth=0):
    global pieces,maximum_depth
    mid=(lo+hi)/2
    _,x,y=at(mid,p)
    if 1+x+y >= 3*mid:
        u=None
    elif sum(at(hi,p)[1:])==2*hi:
        u=Q(3)
    else:
        u=(1+x+y)/mid
    if corner(*at(lo,p),u) and corner(*at(hi,p),u):
        pieces+=1
        maximum_depth=max(maximum_depth,depth)
        return
    assert depth<24, (lo,hi,p,u)
    certify(lo,mid,p,depth+1)
    certify(mid,hi,p,depth+1)


def verify_line(p):
    a,b,c,d=p
    breaks={Q(0),Q(1)}
    def cut(a,b):
        if b and 0<-a/b<1:
            breaks.add(-a/b)
    cut(a,b)
    cut(c,d)
    cut(a+c,b+d-2)
    cut(1+a+c,b+d-3)
    for t in T:
        cut(a-t,b)
        cut(a-t,1+b)
        cut(c,d-t)
    cuts=sorted(breaks)
    for w in cuts:
        _,x,y=at(w,p)
        if x<0 or y<0 or x+y>2*w:
            continue
        u=(1+x+y)/w if 1+x+y<3*w else None
        assert corner(w,x,y,u)
    for lo,hi in zip(cuts,cuts[1:]):
        mid=(lo+hi)/2
        _,x,y=at(mid,p)
        if x<0 or y<0 or x+y>2*mid:
            continue
        certify(lo,hi,p)


if __name__=="__main__":
    assert __debug__
    assert small_log(Q(2))[0]*1000 > 693*UNIT
    assert V[0]==Q(684,1000)
    assert all(a>b for a,b in zip(V,V[1:])) and V[-1]==0
    assert 3*UNIT<3**51
    lines=set()
    for a,b in product(T,(Q(0),Q(-1))):
        for d in T:
            lines.add((a,b,Q(0),d))
        lines.add((a,b,-1-a,3-b))
    for d in T:
        lines.add((Q(-1),3-d,Q(0),d))
    for p in sorted(lines):
        verify_line(p)
    print("corner lines",len(lines))
    print("affine certificates",pieces,"maximum bisection depth",maximum_depth)
    print("natural log constant",V[0],"< .693 < ln(2)")
