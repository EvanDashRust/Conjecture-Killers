"""Independent integer certificates for the exact four-choice cutoff."""
from itertools import combinations,permutations
from math import gcd
from collections import Counter
from check_deficit import cut


def limit(m):
    return ((m-1)**2+1)//2


def small():
    # Exact finite part of the theorem. The independent residue routine
    # bounds every remaining untested target, not a stopping heuristic.
    c=Counter()
    for m in range(3,38):
        for a,b in combinations(range(1,m),2):
            if gcd(a,b,m)!=1:
                continue
            D=(0,a,b,m)
            c["menus"]+=1
            w=limit(m)
            amt=a+b+m
            # Shortest cost with a given residue modulo m. All edge costs
            # are positive, so m-1 steps after deleting a loop suffice.
            R=[None]*m
            R[0]=0
            for _ in range(m-1):
                old=R.copy()
                for i,d in enumerate(old):
                    if d is not None:
                        for v in [a,b]:
                            j=(i+v)%m
                            if R[j] is None or d+v<R[j]:
                                R[j]=d+v
            assert None not in R and all(v%m==j for j,v in enumerate(R))
            for j,d in enumerate(R):
                # L >= amt+d with L == amt+d mod m is representable
                # with all three steps. Earlier L in this class are checked.
                c["rays"]+=1
                for L in range(amt+d-m,w,-m):
                    value,_,_=cut(L,{0},{L},set(D))
                    assert value==3 or L in D,(m,a,b,L,value)
                    c["checked_by_flow"]+=1
            if m>=4:
                value,_,_=cut(w,{0},{w},set(D))
                if value<3:
                    c["sharp_at_w"]+=1
                    assert m>3
    print("Finite part through diameter 37",dict(sorted(c.items())),flush=True)


def check_words(L,steps,words):
    seen=set()
    for w in words:
        assert w and sum(w)==L and set(w)<=steps
        x=0
        for j in w[:-1]:
            x+=j
            assert 0<x<L and x not in seen,(L,steps,words,x)
            seen.add(x)
    assert len(words)==3


def ap_words(c,m,h,L):
    a=m-2*h
    b=m-h
    j=3+((-L*pow(h,-1,m)-3)%m)
    n=(L+j*h)//m
    r=2*n-j
    assert n*m-j*h==L
    if r>=3:
        # j - 3 is made by n-3 digits chosen from {0,1,2}.
        assert 0<=j-3<=2*(n-3)
        return
    if r==2:
        paths=[[a]*(n-1)+[m],[m]+[a]*(n-1),[b]+[a]*(n-2)+[b]]
        c["two_up"]+=1
    else:
        e=j-m
        z=n-h
        assert 0<=e<=2 and z>=3 and L==z*m-e*h
        if e==2:
            paths=[[m]*(z-1)+[a],[a]+[m]*(z-1),[b]+[m]*(z-2)+[b]]
            c["two_down"]+=1
        else:
            assert 0<=r<=1 and r+e>=1
            low=[a]*n
            high=[m]*z
            if r==0:
                paths=[low,[b]+high[1:],high[1:]+[b]]
            elif e==0:
                paths=[high,[b]+low[1:],low[1:]+[b]]
            else:
                paths=[[b]+low[1:],low[1:]+[b],[m,b]+high[2:]]
            c[f"mix_{r}_{e}"]+=1
    check_words(L,{a,b,m},paths)


def double_words(c,u,v,L):
    i=(pow(u,-1,v)*L)%v
    j=(L-i*u)//v
    assert j>=1
    if i>=3 or j>u:
        if i<3:
            i+=v
            j-=u
        assert i>=3 and j>=1 and i*u+j*v==L
        return
    if j==u:
        n=v+i
        def pure(start):
            order=[start]
            while sum(order)+2<=n:
                order.append(2)
            if sum(order)<n:
                order.append(1)
            return [u*x for x in order]
        paths=[pure(1),pure(2),[v]+[u]*i+[v]*(j-1)]
        c["double_v"]+=1
    else:
        assert i==2
        paths=[[v]*j+[2*u],[2*u]+[v]*j,[u]+[v]*j+[u]]
        c["double_u"]+=1
    check_words(L,{u,v,2*u},paths)


def tails():
    c=Counter()
    for m in range(38,145):
        w=limit(m)
        lo=w+1
        for a,b in combinations(range(1,m),2):
            if gcd(a,b,m)!=1:
                continue
            c['triples']+=1
            R={0,a,b}
            V={(i+j)%m for i in R for j in R}
            if len(V)==6:
                t=(m+3)//5
                assert w>=a+b+2*t*(m-1)
                # Proper periodic case in the Kneser estimate.
                for e in [1,2]:
                    if m%e==0:
                        proj={v%(m//e) for v in V}
                        assert e*(len(proj)-1)>=5
                c['six']+=1
            elif a+b==m:
                assert w>=a*b+m
                c["sum"]+=1
            elif b==2*a or m==2*a or m==2*b:
                if b==2*a:
                    u,v=a,m
                elif m==2*a:
                    u,v=a,b
                else:
                    u,v=b,a
                assert gcd(u,v)==1
                if v<u:
                    assert w>=u*v+2*u
                else:
                    for i in range(3):
                        for j in range(max(1,u-4),u+1):
                            L=i*u+j*v
                            if L>w:
                                double_words(c,u,v,L)
                c["redundant"]+=1
            elif 2*(b-a)==m:
                t=m//2
                assert gcd(a,t)==1
                assert w>=t*(t-3)+(t+2)*(t-1)
                c['difference']+=1
            elif 2*b==m+a:
                h=m-b
                for L in range(lo,lo+3*m):
                    ap_words(c,m,h,L)
                c["arithmetic_progression"]+=1
            else:
                raise AssertionError((a,b,m))
    print("Residues and explicit orders",dict(sorted(c.items())),flush=True)


def lower():
    c=Counter()
    for m in range(4,1001):
        u=m//2
        v=m if m%2 else m-1
        w=limit(m)
        if m%2:
            assert w==(v-1)*u
        else:
            assert w==(u-1)*v+u
        no=v if m%2 else 2*u
        assert not any((w-no-i*v)%u==0 for i in range((w-no)//v+1))
        c['witnesses']+=1
        if m<=44:
            f,_,_=cut(w,{0},{w},{0,u,2*u,v})
            assert f<=2
            c['flow']+=1
    print("Last misses",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    small()
    tails()
    lower()
