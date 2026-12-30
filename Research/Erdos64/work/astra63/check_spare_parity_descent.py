"""Arithmetic and structural spot checks for spare_parity_descent.md."""
from itertools import product
from random import Random


def shifted_frames():
    count=0
    for block in product(range(7), repeat=5):
        x=0
        sites=[]
        rigid=0
        short=0
        for kind in block:
            if kind==0:
                h=1
                length=1
                short+=1
            elif kind==1:
                h=2
                length=1
            else:
                length=kind+1
                h=length+kind%3
                rigid+=length
            for j in range(length):
                sites.append(x+j)
            x+=h
        assert len(sites)==len(set(sites))
        assert 3*(2*len(sites)-x-short)>=rigid
        count+=1
    return count


def price_images():
    count=0
    neg=0
    for a,b in product([1,2,4,8,16,32],repeat=2):
        for d in range(1,129):
            total=a+b+d
            if a==d+b:
                assert total==2*a and total>=4
                count+=1
            if min(a,b)>1 and ({a,128-a}&{d+b,d+128-b}):
                assert total in [2*max(a,b), 128]
                neg+=1
    return count,neg


def paired_steps():
    # Build an abstract sequence of exact marked steps, each with two
    # disjoint t,v routes. A spare rung at j=0 may use the second
    # route, never the far pole. Test distinct steps only.
    rng=Random(93027)
    checked=0
    for _ in range(1000):
        uid=iter(range(200))
        u,t=next(uid),next(uid)
        stages=[]
        base=0
        for level in range(5):
            n=rng.randrange(3,8)
            v=next(uid)
            arm=[t]+[next(uid) for _ in range(n-1)]+[v]
            spare=next(uid)
            h,l=rng.randrange(2),rng.randrange(2)
            terminal=next(uid) if l else v
            common=next(uid) if h else u
            stages.append((u,arm,spare,h,l,base))
            t,u=terminal,common
            base+=n+h+l
        for i in range(4):
            for j in range(i+1,5):
                u,A,B,h,l,x=stages[i]
                v,R,S,d,e,y=stages[j]
                a=rng.randrange(len(A)-1)
                b=rng.randrange(len(R)-1)
                path=[u]+([B] if a==0 else [])+A[a:]
                for k in range(i+1,j+1):
                    w,F,G,d,e,p=stages[k]
                    if F[0]==path[-1]:path.pop()
                    path+=F[:b+1] if k==j else F
                if b==0:path.append(S)
                path.append(v)
                for k in reversed(range(i,j)):
                    if stages[k][0]!=path[-1]:
                        path.append(stages[k][0])
                assert path[0]==path[-1]
                assert len(path)-1==len(set(path))
                assert len(path)-1==(1+(a==0))+(1+(b==0))+(y+b)-(x+a)
                checked+=1
    return checked


if __name__=="__main__":
    print("Ordered coordinate patterns",shifted_frames())
    print("Primary ties, two-sign ties",price_images())
    print("Cross-step path and lead tests",paired_steps())
