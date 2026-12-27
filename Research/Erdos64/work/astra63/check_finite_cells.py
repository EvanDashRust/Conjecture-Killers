"""Conservative finite signed count for complete pure parallel cells.
Only assigned powers and the indicated local word tests are used here.
The additional conclusions for lengths three, five and seven use the
secondary R option in finite_cells.md.
"""
from itertools import combinations_with_replacement


def power(x):
    return x>=2 and not x&(x-1)


def cost(x):
    return {"D":1,"R":2}.get(x,0)


def words(length):
    n=length-1
    def grow(w):
        m=len(w)-w.count("W")
        # At most ceil(unfilled / 3) future W's.
        if 2*(m+(n-len(w))-(n-len(w)+2)//3)>length+2:return
        if len(w)==n:
            yield w
            return
        for x in "DVRW":
            if x=="W" and "W" in w[-2:]:
                continue
            if (x in "DR" and any(y in "DR" and power(cost(x)+cost(y)+len(w)-i)
                                  for i,y in enumerate(w))):
                continue
            if len(w)>=2 and (x=="W" or w[-2]=="W") and not set(w[-2:]+x)&set("DR"):
                continue
            yield from grow(w+x)
    return tuple(grow(""))


def coordinates(a,b):
    return [(k,i,x) for k,w in enumerate((a,b)) for i,x in enumerate(w,1) if x!="W"]


def across_ok(a,b):
    L=len(a)+1
    # W at distance two, with V at distance one, against W at distance one
    # or a second such pair across the same pole.
    for x,y in ((a,b),(a[::-1],b[::-1])):
        if x.startswith("VW") and y.startswith(("W","VW")):return False
        if y.startswith("VW") and x.startswith("W"):return False
    for i,x in enumerate(a,1):
        if x not in "DR":continue
        for j,y in enumerate(b,1):
            if y in "DR":
                r=cost(x)+cost(y)
                if power(i+j+r) or power(2*L-i-j+r):
                    return False
    return True


def images(L,arrows):
    left=set()
    right=set()
    for (k,i),p in arrows.items():
        left.update((i+p,2*L-i+p))
        right.update((L-i+p,L+i+p))
    pos={x for x in left if any(power(x+y-L) for y in right)}
    neg={y for y in right if any(power(x+y-L) for x in left)}
    return pos,neg


def witness(A,B,budget):
    L=len(A)+1
    pts=coordinates(A,B)
    variable=[u for u in pts if u[2]=="V"]
    arrows={(k,i):cost(x) for k,i,x in pts if x!="V"}
    a,b=images(L,arrows)
    m=max(len(w)-w.count("W") for w in (A,B))
    if max(m,len(a))+max(m,len(b))>L+budget:return None
    variable.sort(key=lambda u:sum(abs(u[1]-v[1])<3 for v in pts if v[2]!="V"),reverse=True)

    def ok(k,i,p):
        for (r,j),q in arrows.items():
            d=abs(i-j) if r==k else i+j
            if power(d+p+q) or power(2*L-d+p+q):return False
        return True

    def rec(step,ab):
        C,D=ab
        if len(C)+len(D)>L+budget:return None
        if step==len(variable):
            X,Y=images(L,arrows)
            if len(X)+len(Y)>L+budget:return None
            return dict(arrows),X,Y
        k,i,_=variable[step]
        p=4
        while p//2 < 8*L:
            if ok(k,i,p):
                c,d=i+p,L-i+p
                c1=C|{c}
                d1=D|{d}
                if power(c):d1.add(L+c)
                if power(d):c1.add(L+d)
                if len(c1)+len(d1)<=L+budget:
                    arrows[k,i]=p
                    result=rec(step+1,(c1,d1))
                    if result:return result
                    del arrows[k,i]
            p*=2
        return None
    return rec(0,(a,b))


def main():
    for L in [3,5,6,7,9,10,11,12,14]:
        W=words(L)
        standing=[]
        coarse=0
        # Only cells with at least one W; a pair of unmarked-by-W routes
        # is dealt with directly in the proof.
        for x,y in combinations_with_replacement(W,2):
            if "W" not in x+y or not ({"D","R"}&set(x+y)):continue
            if not across_ok(x,y):continue
            coarse+=1
            if witness(x,y,2):
                bound=next(h for h in range(-2,3) if witness(x,y,h))
                standing.append((bound,x,y))
        print("length",L,"words",len(W),"pair tests",coarse,"remaining",len(standing))
        for h,a,b in standing:
            print(" ",h,a,b)
            if L in (6,12):
                assert h==2 and (a[0]==b[0]=="W" or a[-1]==b[-1]=="W")
            if L==3:
                assert h>=2 and "R" in a+b
            if L==5:
                assert h>=1 and all(w[0]==w[-1]=="R" for w in (a,b))
            if L==7:
                assert h>=1 and a==b=="WVRRVW"
            assert L in (3,5,6,7,12)
if __name__=="__main__":
    assert __debug__
    main()
