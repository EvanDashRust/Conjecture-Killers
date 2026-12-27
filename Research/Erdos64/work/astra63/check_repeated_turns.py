"""Checks for the repeated-socket obstruction. Standalone Python 3.10+.
A band (i,j,x,y) is exactly q*[i,j] + [x,y] over integers.
No enumeration of the enormous physical graph is needed.
"""
from collections import Counter
from itertools import combinations,product
assert __debug__

def power(x):return x>=4 and not x&(x-1)
def add(A,B,d=0):
    return [(i+u,j+v,x+z+d,y+w+d) for i,j,x,y in A for u,v,z,w in B]
def singleton(i,x):return (i,i,x,x)
def shift(A,d):return [(i,j,x+d,y+d) for i,j,x,y in A]

def widen(A,x,y):return [(i,j,a+x,b+y) for i,j,a,b in A]
def logical():
    # 0,1,2 are sockets. Each is in its own triangle, with one
    # edge to a new apex, label 9. The three bundle slots join corners.
    G=[set() for _ in range(10)]
    for i in range(3):
        a=3+2*i; b=a+1
        for x,y in [(i,a),(i,b),(a,b),(i,9),(b,3+2*((i+1)%3))]:
            G[x].add(y);G[y].add(x)
    assert all(len(a)==3 for a in G)
    for u,v in combinations(range(10),2):
        s=next(x for x in range(10) if x not in (u,v))
        seen={s,u,v};Q=[s]
        for x in Q:
            for y in G[x]:
                if y not in seen:seen.add(y);Q.append(y)
        assert len(seen)==10
    print("logical completion cubic 3-connected on ten sites")

def verify(h):
    assert h>=64 and power(h)
    q=1024*h;T=q*q
    A=[(3,q//4,h,3*h),(4,4,-1,1)]
    B=[(3,q//4,h,3*h),(8,8,-1,1)]
    C=[(4,q//2+2,h//4,6*h),(q//2+4,q-1,h//4,6*h),singleton(q//2+3,h//4),
       (8,8,1,h//4-1),singleton(3,2*h-5),singleton(3,2*h+1),
       singleton(q//2-3,-2*h),(q,q,-4*h,-3)]
    def extrema(A):return min(i*q+x for i,j,x,y in A),max(j*q+y for i,j,x,y in A)
    def misses(A):
        # All totals are at least q, so any relevant dyadic is q times a power.
        for i,j,x,y in A:
            assert i*q+x>=q and -q<x<=y<q
            if x<=0<=y and 1<<(i-1).bit_length()<=j:return False
        return True
    def subset(A,X):
        i,j,x,y=X
        return any(a<=i<=j<=b and c<=x<=y<=d for a,b,c,d in A)
    def symbols(D):
        return len(D),extrema(D)
    # Route costs inside a bundle are the displayed costs less 1,1,2.
    # Check the room for disjoint switches after removing both depth-d arms.
    local=0
    for D,d,e in [(A,3,1),(B,3,1),(C,5,2)]:
        assert len(D)==1<<(d-2)
        for i,j,x,y in D:
            w=i*q+x-e-2*d
            assert w>=2*(j-i+y-x)+1
        # Every two different leaves of this parallel bundle meet at
        # an ancestor of depth c on each side. Check all depths.
        for X,Y in combinations(D,2):
            for c in range(2,d):
                assert misses(add([X],[Y],-2*e-2*c))
                local+=1
    assert not power(q+2)
    AB=add(A,B)
    assert all(subset(widen(C,0,2),X) for X in widen(AB[:-1],-1,2))
    assert AB[-1]==(12,12,-2,2)
    assert misses(widen(add(AB,C),-7,-4))
    # The third socket is bypassed via the triangle edge for proper turns.
    # At the two used sockets choose either a direct incidence or a detour.
    properY=widen(A,0,2)+widen(add(B,C),-3,-1)
    properZ=widen(B,0,2)+widen(add(A,C),-3,-1)
    Y=widen(A,0,2)+widen(add(B,C),-3,0)
    Z=widen(B,0,2)+widen(add(A,C),-3,0)
    W=widen(C,0,2)+widen([AB[-1]],-1,2)
    F=Y+Z
    assert misses(W) and misses(add(W,W))
    for U in (Y,Z,W,F,properY,properZ,widen(C,0,2)):
        assert all(-12*h<=x<=y<=12*h for i,j,x,y in U)
        # Include initial 0. Bound coarse gaps; all remainders are small.
        j=0
        for a,b,x,y in sorted(U):
            assert a<=j+3
            j=max(j,b)
        assert extrema(U)[0]>q
    assert extrema(F)[1]==5*T//4+3*h-3
    assert T<extrema(F)[1]+64*h<2*T
    # Proper and unrestricted socket tests.
    for M,D in [(A,4),(B,8)]:
        assert subset(M,(D,D,-1,1))
    assert subset(C,(8,8,1,2))
    for U in (properY,properZ):
        assert subset(U,(q//2,3*q//4-3,-7*h//8,7*h//8))
        assert subset(U,(q+3,5*q//4,-7*h//8,7*h//8))
    # Every coarse j in [4,q-1] supplies the small chosen W remainder.
    assert subset(W,(4,q//2+2,h//4,h//4))
    assert subset(W,(q//2+4,q-1,h//4,h//4))
    assert subset(W,singleton(q//2+3,h//4))
    assert subset(W,(q,q,-4*h,-1))
    # One or two label turns meet all the claimed shifts except zero.
    CW=widen(C,0,2)
    for U,t in [(CW,1),(add(CW,CW),2)]:
        for b in range(-t*h//16,t*h//16+1):
            assert misses(shift(U,b))==(b==0)
    # Check the general inequalities at short words. The all-length proof
    # is in repeated_turns.md. This check never assumes simultaneous visits.
    for s,w in product(range(65),repeat=2):
        k=s+w
        if not k or (not s and w<=2):continue
        t=w//3;r=w-t
        lo=s*q//2+4*r+q*t
        hi=s*5*q//4+(q-1)*r+q*t
        if not w and s<=2:
            assert power(lo)
        else:
            if s:assert s*(q//4-3)+r*(q-5)>=q//2+3
            assert hi>=2*lo
        assert -7*h*s//8+h*r//4-4*h*t<=-k*h//16
        assert 7*h*s//8+h*r//4-t>=k*h//16
    # Each fixed-end rail wins over the corresponding arm.
    assert 64*h+extrema(F)[1]<2*T
    print("h",h,"q",q,"T",T,"local branch comparisons",local)
    print("extrema",*[extrema(U) for U in (Y,Z,W,F)],"access",64*h,
          "records",q*h,"rail edges",5*T+256*h)

def rail():
    # Contract each private block to a three-tip star. Suppress all rail
    # positions not carrying an active record, retaining the two labels.
    patterns=Counter()
    for k in range(1,5):
        y,z=0,k+1
        G=[set() for _ in range(2*k+2)]
        def edge(x,u):
            G[x].add(u);G[u].add(x)
        for i in range(k+1):edge(i,i+1)
        centers=set(range(k+2,2*k+2))
        for i in range(1,k+1):
            for j in [0,i,k+1]:edge(i+k+1,j)
        def go(P):
            x=P[-1]
            if len(P)>=3 and P[0] in G[x] and P[1]<x and centers<=set(P):
                yield P
            for u in sorted(G[x]):
                if u>P[0] and u not in P:yield from go(P+(u,))
        for x in range(z+1):
            for P in go((x,)):
                a=b=f=j=0
                for i,u in enumerate(P):
                    if u in centers:
                        if y in [P[i-1],P[(i+1)%len(P)]] and z in [P[i-1],P[(i+1)%len(P)]]:b+=1
                        else:a+=1
                    elif P[i-1]<=z:
                        if u in (y,z) or P[i-1] in (y,z):f+=1
                        else:j+=1
                patterns[a,b,f,j]+=1
                if not a and not f:assert (a,b,f,j)==(0,2,0,0)
                else:
                    assert 52*a-7*b+127*f-j>0
                    assert 76*a+7*b+129*f+j<1024
    print("rail cycle types (accesses, direct label turns, outer rail arcs, middle rail arcs)")
    print(sorted(patterns.items()))

def toy():
    # A literal small arc made from independent switches.
    def make(q,l,j,t):
        G=[set() for _ in range(l+1)]
        def edge(x,y):G[x].add(y);G[y].add(x)
        for v in range(l):edge(v,v+1)
        for k in range(j+t):
            x=2*k+1;start=x
            for _ in range(q if k<j else 1):
                G.append(set());edge(x,len(G)-1);x=len(G)-1
            edge(x,start+1)
        def dfs(P):
            if P[-1]==l:yield len(P)-1
            else:
                for y in G[P[-1]]:
                    if y not in P:yield from dfs(P+(y,))
        return set(dfs((0,)))
    for j,t in product(range(5),repeat=2):
        assert make(8,17,j,t)=={17+8*x+y for x in range(j+1) for y in range(t+1)}
    print("literal series controls",25)
if __name__=='__main__':
    logical()
    toy()
    rail()
    for h in (64,128,512):verify(h)
    print("OK")
