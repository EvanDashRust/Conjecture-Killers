"""Finite controls for grouped signed interpolation and four-price spacing."""
from itertools import combinations,product
from math import gcd,ceil
import random
from collections import Counter

C=Counter()
rng=random.Random(281944)


def groups():
    # Check the central interval with the normalized one-choice-per-group sets.
    for B in range(3,36):
        for _ in range(4):
            sets=[]
            k=7
            for j in range(50*B+4*k+10):
                d=rng.randrange(1,B+1)
                ds=[d]
                while (h:=gcd(*ds))!=1:
                    x=rng.randrange(1,B+1)
                    if x%h:ds.append(x)
                assert len(ds)<=B.bit_length()
                sets.append({0,*ds})
            H=sum(max(A) for A in sets)
            K=sum(len(A)-1 for A in sets)
            e=ceil(12*B*H/K)
            bits=1
            for A in sets:
                old=bits
                for d in A:bits|=old<<d
            assert H-2*e>=k
            assert ((bits>>e)&((1<<(H-2*e+1))-1))==(1<<(H-2*e+1))-1
            C["normalized grouped sums"]+=1


def unpack():
    for m in range(30,220):
        B=m//5
        for _ in range(9):
            data=[]
            for _ in range(22):
                p=rng.randrange(3,B*2-3)
                q=rng.randrange(0,B*2)
                h=rng.choice([-3,-2,-1,1,2,3])
                data.append((p,q,p+h,q))
            sums={0:0}
            found=False
            for j,(p,q,u,v) in enumerate(data):
                for z,mask in list(sums.items()):
                    new=z+p-q
                    if new in sums:
                        a=sums[new];b=mask|(1<<j)
                        first=second=0
                        for i,item in enumerate(data):
                            coefficient=((a>>i)&1)-((b>>i)&1)
                            x,y=item[2:] if i==j else item[:2]
                            if coefficient>0:
                                first+=x
                                second+=y
                            elif coefficient<0:
                                first+=y
                                second+=x
                            else:
                                first+=x
                                second+=x
                        assert abs(first-second)==abs(u-v-p+q)
                        C["isolated deviations from a signed collision"]+=1
                        found=True
                        break
                    sums[new]=mask|(1<<j)
                if found:break
            assert found


def good(S,g):
    arr=sorted({p-q for p in S for q in S})
    return all(y-x>g for x,y in zip(arr,arr[1:]))


def chords():
    for a,b,c,d in combinations(range(1,35),4):
        p=c-a-1; q=d-b-1; w=b-a+d-c-2
        assert w-q+p==2*(b-a-1)
        C["single reversal identities"]+=1
    for g in [5,6,7,9,11,15]:
        l=g//2
        for width in [53,82,111,189,317]:
            for _ in range(14):
                chosen=[]
                S={0}
                for _ in range(350):
                    a=rng.randrange(width-g-1)
                    c=rng.randrange(a+g+2,width+1)
                    if (a,c) in chosen:continue
                    news={c-a-1}
                    for u,v in chosen:
                        if u<a<v<c or a<u<c<v:
                            news.add(abs(u-a)+abs(v-c)-2)
                    if good(S|news,g):
                        chosen.append((a,c))
                        S|=news
                for arr in [chosen,[(width-b,width-a) for a,b in chosen]]:
                    for parity in [0,1]:
                        rep={a:b for a,b in arr if a%2==parity}
                        ordered=sorted(rep.items())
                        seen=set()
                        keep=[]
                        for a,b in ordered:
                            if a//l in seen:
                                assert not any(q<a<r<b for q,r in ordered)
                                keep.append((a,b))
                            else:seen.add(a//l)
                        assert len(keep)*g<=2*width
                        C["laminar representative tests"]+=1


def trips():
    for a,b,c,x,y in product(range(1,8), repeat=5):
        first=x-a-b
        second=y-b-c
        final=x+y-a-c
        assert final-first-second==2*b
        C["tripod four-price identities"]+=1


if __name__=="__main__":
    groups()
    unpack()
    chords()
    trips()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
