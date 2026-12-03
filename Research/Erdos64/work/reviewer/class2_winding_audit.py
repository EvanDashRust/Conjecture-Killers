"""Independent finite arithmetic and sheet-visit tests for odd class-two windings."""
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd


A7 = ((0,5),(0,6),(1,3),(1,5),(2,4),(2,6),(3,4),(3,5),(4,6))
H15 = ((0,9),(0,13),(1,10),(1,14),(2,11),(2,12),(3,7),(3,9),(3,11),
       (4,8),(4,10),(4,12),(5,6),(5,7),(5,13),(6,8),(6,14),(7,13),
       (8,14),(9,11),(10,12))


@cache
def paths(E,a,b):
    if a==b: return ((a,),)
    out=[]
    for e in E:
        if a not in e: continue
        v=e[0]+e[1]-a
        residual=tuple(f for f in E if a not in f)
        out.extend((a,)+p for p in paths(residual,v,b))
    return tuple(out)


def sumsets(A,B):
    return {i+j for i in A for j in B}


def intervals(S):
    empty=None
    for i in sorted(S):
        if empty is None: empty=last=i
        elif i==last+1: last=i
        else:
            yield empty,last
            empty=last=i
    if empty is not None:yield empty,last


def scale_covered(rows):
    # A dyadic times any positive scalar has a representative in [1,2].
    # Normalize all closed intervals by powers of two and cover this domain.
    windows=[]
    for lo,hi in rows:
        while lo>=2:
            lo/=2;hi/=2
        while hi<1:
            lo*=2;hi*=2
        for factor in (Fraction(1,2),1,2):
            p,q=lo*factor,hi*factor
            if p<=2 and q>=1:windows.append((max(1,p),min(2,q)))
    pos=1
    for p,q in sorted(windows):
        if p>pos:return False
        pos=max(q,pos)
        if pos>=2:return True
    return False


def hit(L,U):
    return 1<<(L-1).bit_length()<=U


def resolved(data,model):
    q,K=model
    if q==3:
        return any(hit(q//gcd(q,k*j)*l,q//gcd(q,k*j)*u) for k,j,l,u in data if max(k,j)<=K)
    return scale_covered({(Fraction(l,gcd(q,k*j)),Fraction(u,gcd(q,k*j))) for k,j,l,u in data if max(k,j)<=K})


def rectangle_types():
    kinds=set()
    for E,active in ((A7,A7),(H15,((5,6),))):
        for edge,s in product(active,range(3)):
            F=tuple(e for e in E if e!=edge);a,b=edge
            stem=sumsets({len(p)-1 for p in paths(F,s,a)},{len(p)-1 for p in paths(F,b,s)})
            lap={len(p) for p in paths(F,a,b)}
            kinds.add((tuple(sorted(stem)),tuple(sorted(lap))))
    return kinds


def rectangular():
    kinds=rectangle_types()
    models=((3,2),(5,3),(15,3),(9,3))
    passed=[0]*len(models)
    exponents=(3,9,27,81,243)
    exact={e:0 for e in exponents};last_fail=[]
    all_scale=0
    for (A,B),(C,D) in combinations_with_replacement(sorted(kinds),2):
        for r in range(4):
            for s in range(r+1):
                X=sumsets(sumsets(A,C),range(4+8*r+4*s,5+14*r+14*s));data=[];special=[]
                for k in range(1,5):
                    Y=X
                    for j in range(1,5):
                        data.extend((k,j,l,u) for l,u in intervals(Y))
                        if k in (1,2,4) and j in (1,2,4):
                            # Four independent crossings. There is no requirement
                            # that the reverse copies use the same internal paths.
                            special.extend((k,j,l,u) for l,u in intervals(sumsets(Y,Y)))
                        Y=sumsets(Y,D)
                    X=sumsets(X,B)
                for z,model in enumerate(models):passed[z]+=resolved(data,model)
                for e in exponents:
                    good=any(hit(e*l,e*u) for k,j,l,u in special if max(k,j)<=2)
                    exact[e]+=good
                    if not good:last_fail.append((e,A,B,C,D,r,s))
                all_scale+=scale_covered({(Fraction(l),Fraction(u)) for _,_,l,u in special})
    print('endpoint signatures',len(kinds),'rectangle cases by q classification',passed,flush=True)
    assert passed==[550]*4
    print('common-order rectangles, arbitrary multiplier',all_scale,'exact with sides at most 2',exact,flush=True)
    assert all_scale==550 and all(exact[e]==550 for e in (3,9,27,81))
    assert last_fail==[(243,(4,5,6),(5,6,7),(4,5,6),(5,6,7),0,0)]
    assert 243*54<=16384<=243*74


def theta_phases(k,j):
    # (arm,direction); after the last +u and first -t the adjacent inverse
    # pair of arm-zero crossings cancels. Build both sheet coordinates.
    T=((1,1),(0,-1));U=((2,1),(0,-1))
    inv=lambda seq:tuple((a,-d) for a,d in reversed(seq))
    raw=T*k+U*j+inv(T)*k+inv(U)*j
    w=[]
    for a,d in raw:
        if w and w[-1]==(a,-d):w.pop()
        else:w.append((a,d))
    x=y=side=0;seen=set()
    for a,d in w:
        assert (x,y,side) not in seen
        seen.add((x,y,side))
        assert (side,d) in ((0,1),(1,-1))
        side=1-side
        x+=d*(a==1);y+=d*(a==2)
        assert 0<=x<=k and 0<=y<=j
    assert (x,y,side)==(0,0,0)
    assert tuple(sum(a==z for a,d in w) for z in range(3))==(2*(k+j-1),2*k,2*j)


def theta_data(e,ab,K):
    E=A7+(ab,);data=set()
    for a,b in combinations(range(7),2):
        for tri in combinations(paths(E,a,b),3):
            if any(set(p[1:-1])&set(q[1:-1]) for p,q in combinations(tri,2)):continue
            enc=[{tuple(sorted(pair)) for pair in zip(p,p[1:])} for p in tri]
            out=[i for i,row in enumerate(enc) if ab in row]
            if len(out)!=1:continue
            outer=out[0]
            if not any(e in row for i,row in enumerate(enc) if i!=outer):continue
            lens=[(len(p)-1,len(p)-1) for p in tri]
            lo,hi=lens[outer];lens[outer]=(lo+8,hi+14)
            for spec in permutations(lens):
                for k,j in product(range(1,K+1),repeat=2):
                    weights=k+j-1,k,j
                    l=sum(x*t for (x,_),t in zip(spec,weights))
                    u=sum(y*t for (_,y),t in zip(spec,weights))
                    data.add((k,j,l,u))
    return data


def triangle():
    models=((3,2),(5,3),(15,3),(9,3))
    passed=[0]*len(models);bad=[];generic=0
    for k,j in product(range(1,4),repeat=2):theta_phases(k,j)
    for edge,pair in product(A7,combinations(range(3),2)):
        data=theta_data(edge,pair,3)
        row=[resolved(data,model) for model in models]
        generic+=scale_covered({(Fraction(l),Fraction(u)) for k,j,l,u in data if max(k,j)<=2})
        for i,p in enumerate(row):passed[i]+=p
        if not all(row):bad.append((edge,pair,row))
    print('triangle types by q classification',passed,'failures',bad,flush=True)
    print('common-order thetas, arbitrary multiplier even with sides at most 2',generic)
    assert passed==[27]*4 and generic==27


def torus_shapes():
    # Start from the joining edge at (0,0); translate and reverse to this.
    # A coordinate stores actual lattice displacement, not just its residue.
    origins=set();shape={}
    def go(x,y,b,visit,edges,area):
        for dx,dy,c in ((0,0,1-b), *(((-1,0,0),(1,0,0)) if not b else ((0,-1,1),(0,1,1)))):
            u,v=x+dx,y+dy;node=(u%3,v%3,c)
            if node==(0,0,0):
                if (u,v)==(0,0) and len(edges)>2:
                    cycle=edges+[(dx,dy)]
                    ar=abs(area+x*dy)
                    if ar and not ar&(ar-1):
                        m=cycle.count((0,0))//2
                        a=sum(abs(h) for h,k in cycle)
                        z=sum(abs(k) for h,k in cycle)
                        key=m,a,z,ar
                        shape.setdefault(key,cycle)
                continue
            if node not in visit:
                go(u,v,c,visit|{node},edges+[(dx,dy)],area+x*dy)
    go(0,0,1,{(0,0,0),(0,0,1)},[(0,0)],0)
    return shape


def exceptional():
    shape=torus_shapes()
    print('torus polygons',(sorted(shape)),flush=True)
    lengths=[]
    for (m,a,b,area),word in shape.items():
        # Both exceptional end modules have consecutive T=[4,6], L=[5,7].
        lo=12*m+5*(a+b-2*m);hi=16*m+7*(a+b-2*m)
        lengths.append((Fraction(lo),Fraction(hi)))
    print('uniform obstruction eliminated',scale_covered(lengths),flush=True)


if __name__=='__main__':
    import sys
    if 'tri' in sys.argv:triangle()
    if 'rect' in sys.argv:rectangular()
    if 'exception' in sys.argv:exceptional()
