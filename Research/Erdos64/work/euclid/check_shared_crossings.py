"""Simple circuits with two uses of different arms at the same site.
Large tests use integer data only. No original-minimum or degree claim.
"""
from collections import Counter
from itertools import product,pairwise
from random import Random
from fractions import Fraction as F
import networkx as nx


def pace(cnt,rng):
    for _ in range(1000):
        # The next fork can follow an intervening unary string.
        ps=sorted([i for i in range(21) for _ in range(rng.randrange(3))],reverse=True)
        ss=[rng.randint(y,x) for x,y in pairwise(ps)]
        assert ss==sorted(ss,reverse=True)
        assert max(Counter(ss).values(),default=0)<=3
        t=[a+b for a,b in zip(ss[::2],ss[1::2])]
        assert max(Counter(t).values(),default=0)<=3
        cnt["greedy lists"]+=1


def small(cnt,rng):
    for _ in range(40):
        k=rng.randint(1,5)
        G=nx.Graph()
        def chain(u,v,d):
            p=[u]+[("inner",G.number_of_edges(),i) for i in range(d-1)]+[v]
            nx.add_path(G,p)
            return p
        m=2*k+1
        rails=[[chain((i,j),(i,j+1),rng.randrange(1,4)) for j in range(m)]
               for i in (0,1)]
        crossings={j:[chain((0,j),(1,j),w) for w in range(9+j,11+j)]
                   for j in range(1,m)}
        for seed in ('arm','crossing'):
            left=[chain("v",(0,0),3+t) for t in range(3 if seed=='arm' else 1)]
            right=chain((0,m),"v",4)
            for arm in left:
                for choices in product(range(5),repeat=k):
                    if seed=='crossing' and not choices[0]:
                        continue
                    p=arm[:]
                    expected=len(arm)+len(right)-2+sum(len(t)-1 for t in rails[0])
                    def join(t):
                        assert p[-1]==t[0]
                        p.extend(t[1:])
                    for j in range(m):
                        if j%2==0 or not choices[j//2]:
                            join(rails[0][j])
                            continue
                        digit=choices[j//2]-1
                        a=crossings[j][digit//2]
                        b=crossings[j+1][digit%2]
                        join(a)
                        join(rails[1][j])
                        join(b[::-1])
                        expected+=len(a)+len(b)-2+len(rails[1][j])-len(rails[0][j])
                    join(right)
                    assert p[0]==p[-1]=='v' and len(p)==expected+1
                    assert len(set(p))==expected
                    assert all(G.has_edge(x,y) for x,y in pairwise(p))
                    cnt["simple "+seed+" circuits"]+=1


def large(cnt,rng):
    # Adaptive rank distance 800. Verify the final power with the actual
    # selected subset, the residual run position and both rail tracks.
    q=10**6
    n=16000
    W=10**4
    originals=[]
    for _ in range(32):
        first=[rng.choice([1,2]) for _ in range(2*n+1)]
        second=[rng.choice([1,2]) if a==1 else 1 for a in first]
        s=[1099000]
        for a,b in zip(first,second):
            s.append(s[-1]-a-b)
        assert s[-1]>=q
        b=[s[i]+s[i+1]+second[i]-first[i] for i in range(1,2*n+1,2)]
        assert len(set(b))==n and b==sorted(b,reverse=True)
        lo=sum(first)+20000
        r=n//20
        base=lo+sum(b[r:2*r])
        width=W
        for j in range(r):
            d=b[j]-b[j+r]
            assert 0<d<=W
            width+=d
        assert width>3*q
        high=base+width
        target=1<<(base-1).bit_length()
        i=2*r
        while high<target:
            assert b[i]<=width
            high+=b[i]
            i+=1
        assert i<=n and high>=target
        chosen=set(range(r,i))
        rem=target-lo-sum(b[j] for j in chosen)
        assert 0<=rem<=width
        for j in range(r-1,-1,-1):
            d=b[j]-b[j+r]
            width-=d
            if rem>width:
                chosen.remove(j+r)
                chosen.add(j)
                rem-=d
            assert 0<=rem<=width
        price=20000+rem
        for j,cost in enumerate(first):
            if j%2 and j//2 in chosen:
                price+=s[j]+s[j+1]+second[j]
            else:
                price+=cost
        assert price==target and width==W
        cnt["reconstructed powers"]+=1
        originals.append((target,len(chosen),rem))
    return originals[:3]


def scale(cnt):
    # Check proof constants without allocating arrays at their huge sizes.
    for denominator in range(5,501):
        delta=F(1,denominator)
        H=32*denominator
        beta=delta/(48*(2*H+1))
        D=int(1000/beta)
        W=int(100*D/beta)
        q=10**6*W**2
        h=int(delta*q/2)
        m=(h-4)//2
        n=int(beta*q)
        assert m>=delta*q/8 and m-q//(10*H)>=F(m,2)
        assert m>=6*(2*H+1)*n
        assert n//2-D-F(2,5)*D*q/W>=F(n,3)
        r=n//20
        assert r*D>3*q
        assert 19*q*(n-2*r)>q*n+23*q*r
        cnt["rational constant checks"]+=1


if __name__=="__main__":
    cnt=Counter()
    rng=Random(640623)
    pace(cnt,rng)
    small(cnt,rng)
    print("First three (power, number of increments, seed offset)",large(cnt,rng))
    scale(cnt)
    print(sorted(cnt.items()))
