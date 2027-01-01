"""Tests for the interval hierarchy and physical pentagon socket lifts."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


rng=Random(64953)
counts=Counter()


def bands():
    lam=Fraction(45,32)
    for drops in [(5,)*5,(5,5,5,5,4),(2,3),(3,3,5),(2,5,5),(3,4,4),(3,3,4)]:
        assert sum(lam**(-x) for x in drops)<1
    assert lam**128<2**63 and lam**3<3
    assert Fraction(127,128)**64>Fraction(1,2)
    assert 3*256**2*2**12<2**33 and 2048*4096*513<2**33
    assert (Fraction(1,15)-Fraction(1,256))*1024>Fraction(17*16,5)+1
    for scale in (3,11,17,24,53):
        lo=scale*64
        hi=(17*lo-1)//12
        def good(x):
            while x>hi:
                x=(x+1)//2
            while x and x<lo:
                x*=2
            return lo<=x<=hi
        # Try values just below the upper endpoint on rational grids.
        for extra in range(0,hi-lo+1,max(1,lo//93)):
            n=lo+extra
            candidates=[i for i in range(1,n) if good(i) and good(n-i)]
            for _ in range(12):
                rng.shuffle(candidates)
                pts=[0,n]
                for i in candidates[:40]:
                    if all(good(abs(i-j)) for j in pts):
                        pts.append(i)
                X=sorted(pts)
                s=3*hi-4*lo
                L=[x for x in X if x<=extra]
                R=[n-x for x in X if n-x<=extra]
                mid=[x for x in X if extra<x<lo]
                x,y=max(L),max(R)
                if 4*extra<=s:
                    assert all(4*min(i,n-i)<=s or 4*lo-2*hi<=4*i<=hi or
                               4*lo-2*hi<=4*(n-i)<=hi or
                               lo<=2*i<=lo+2*extra for i in X)
                    counts["small ends"]+=1
                    continue
                assert all(lo<=2*i<=hi and lo<=2*(n-i)<=hi for i in mid)
                z=max(mid)-min(mid) if mid else 0
                if x+y>extra:
                    assert all(4*i<=s or 4*lo-2*hi<=4*i<=hi for i in L+R)
                    assert 2*z<=s
                    counts["split outer"]+=1
                elif not mid:
                    assert 4*min(x,y)<lo and 2*max(x,y)<lo
                    counts["empty middle"]+=1
                else:
                    if 4*(min(mid)-x)<=hi or 4*(n-max(mid)-y)<=hi:
                        if 4*(min(mid)-x)>hi:
                            x,y=y,x
                        assert 4*y<=s and (4*x<lo or 4*z<=s)
                        counts["low gap"]+=1
                    else:
                        assert 2*(z+max(x,y))<=hi-lo
                        counts["high gaps"]+=1
    # Exact phase test for the two shift classes at the stated spacing.
    for h in (2,4):
        for d in range(128,16385):
            v=h+d
            prev=1<<((v-1).bit_length()-1)
            if 3*v<4*prev:
                assert 31*prev<=32*d and 3*d<4*prev
                counts["admissible gaps"]+=1


def ring_lifts():
    # Build a literal physical ring of pentagons and five-lists.
    for h in range(2,9):
        for a,f in product(range(h+1),repeat=2):
            edges=set()
            def put(u,v):
                assert u!=v
                z=frozenset((u,v))
                assert z not in edges
                edges.add(z)
            def polygon(row):
                for i,j in zip(row,row[1:]+row[:1]):
                    put(i,j)
            P=[[(i,k) for k in range(5)] for i in range(h)]
            for row in P:
                polygon(row)
            menus=[]
            for i in range(h):
                ts=[[(i,k,j) for j in range(3)] for k in range(5)]
                for row in ts:
                    polygon(row)
                for k in range(5):
                    put(ts[k][2],ts[(k+1)%5][0])
                y=2 if i<f else 1
                r=1 if i<a else 2
                put(P[i][y],ts[0][1])
                put(ts[r][1],P[(i+1)%h][0])
                ways={}
                for p_arc in [P[i][:y+1],[P[i][0]]+P[i][y:][::-1]]:
                    for step in (1,-1):
                        walk=[0]
                        while walk[-1]!=r:
                            walk.append((walk[-1]+step)%5)
                        for choices in product((0,1),repeat=len(walk)):
                            path=p_arc[:]
                            for k,x in enumerate(walk):
                                t=ts[x]
                                start=1 if k==0 else 1-step
                                end=1 if k==len(walk)-1 else 1+step
                                path.append(t[start])
                                if choices[k]:
                                    path.append(t[3-start-end])
                                path.append(t[end])
                            assert len(set(path))==len(path)
                            ways.setdefault(len(path),path)
                menus.append(ways)
            allpaths={0:[]}
            for ways in menus:
                allpaths={l+j:p+path for l,p in allpaths.items()
                          for j,path in ways.items()}
            for price in range(9*h,16*h+1):
                tour=allpaths[price]
                assert len(set(tour))==len(tour)==price
                assert all(frozenset((u,v)) in edges for u,v in zip(tour,tour[1:]+tour[:1]))
                counts["actual ring lengths"]+=1


def odd_words():
    def blocked(r,diagonal):
        lo=2+2*r+diagonal
        hi=5+3*r-diagonal
        return any(lo<=p<=hi for p in (4,8,16,32,64,128))
    def visit(w,n,z,graph):
        if len(w)==n:
            if w[-1]==0:
                return 0
            e=frozenset((0,w[-1]))
            return int(all(i in {0,n-2} for i in graph.get(e,())))
        total=0
        i=len(w)
        for k in range(min(z,2+max(w))):
            if k==w[-1]:
                continue
            j=frozenset((k,w[-1]))
            if any(t!=i-2 for t in graph.get(j,())):
                continue
            if any(k==name and all(blocked(i-l+1,d) or blocked(n-i+l+1,d) for d in (0,1))
                   for l,name in enumerate(w)):
                continue
            total+=visit(w+[k],n,z,{**graph,j:graph.get(j,[])+[i-1]})
        return total
    for n in (5,9,17,19):
        assert visit([0],n,4,{})==0
        counts["word exclusions"]+=1
    assert visit([0],5,5,{})>0


def budgets():
    for m in range(1,151):
        for b in range(0,5*m+1):
            if (5*m-b)%2:
                continue
            for odd in range(b%2,min(m,b)+1,2):
                rank=(3*m-b)//2+1
                cap=2*m-(b-odd)//2
                assert (5*rank<3*cap)==(2*b+3*odd>3*m+10)
                counts["hole thresholds"]+=1
    for m in range(1,2000):
        # Maximize by rounding in the adverse directions.
        x=(259*m+2475)//1034
        a=3*m//11
        b=(5*m+8*x+4*a)//9
        odd=(m+4*x)//5
        assert b<4*m and 2*b+3*odd<=3*m+10
        counts["final inequalities"]+=1
    for j in range(2,100):
        for special in range(j+1):
            for diagonal in range(j+1):
                cheap=4*j+2*special+diagonal
                high=8*j+3*special-diagonal
                if diagonal<=3*special:
                    assert cheap<=7*j and high>=8*j
                    counts["mixed cycle tests"]+=1


if __name__=="__main__":
    bands()
    ring_lifts()
    odd_words()
    budgets()
    print("finite controls",sorted(counts.items()))
