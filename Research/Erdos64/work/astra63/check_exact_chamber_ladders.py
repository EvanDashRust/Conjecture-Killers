"""Finite routing and arithmetic checks for exact_chamber_ladders.md.

No physical assumptions on the synthetic exact blocks are tested.
"""
from collections import Counter
from itertools import combinations,product
from random import Random

rng=Random(641331)
stats=Counter()


def connect(G,a,b):
    assert a!=b and (a not in G or b not in G[a])
    G.setdefault(a,set()).add(b)
    G.setdefault(b,set()).add(a)


def build(intervals,r):
    d=intervals[0][1]+1
    G={}
    for i in range(d):
        connect(G,i,i+1)
    bypass=[]
    new=d+1
    for a,b in intervals:
        B=[a]+list(range(new,new+b-a-1))+[b]
        new+=b-a-1
        for u,v in zip(B,B[1:]):
            connect(G,u,v)
        bypass.append(B)
    assert 0<r<d
    lengths=set()
    queue=[(0,frozenset([0]))]
    while queue:
        u,used=queue.pop()
        if u==r:
            lengths.add(len(used)-1)
            continue
        for v in G[u]-used-{d}:
            queue.append((v,used|{v}))
    assert lengths and max(lengths)<=d+2*sum(b-a for a,b in intervals)
    stats["small reverse maxima"]+=1
    for mask in range(1<<(len(intervals)-1)):
        if mask&(mask<<1):
            continue
        P=[0]
        gains=0
        for i,(a,b) in enumerate(intervals[:-1]):
            if mask&(1<<i):
                c,e=intervals[i+1]
                P.extend(range(P[-1]+1,a+1))
                P.extend(bypass[i][1:])
                P.extend(range(b-1,e-1,-1))
                P.extend(bypass[i+1][-2::-1])
                gains+=2*(b-c)
        P.extend(range(P[-1]+1,r+1))
        assert len(set(P))==len(P) and d not in P
        assert all(v in G[u] for u,v in zip(P,P[1:]))
        assert len(P)-1==r+gains and r+gains in lengths
        stats["nested paired reversals"]+=1


def reversals():
    for depth in range(1,9):
        for _ in range(80):
            a=1
            b=1+rng.randint(3,6)
            I=[(a,b)]
            for i in range(depth-1):
                u,v=rng.randint(1,3),rng.randint(1,3)
                I=[(a+u,b+u) for a,b in I]
                I.insert(0,(1,I[0][1]+v))
            r=rng.randint(I[-1][0]+1,I[-1][1]-1)
            build(I,r)


def split_tests():
    for d in range(5,100):
        for eta in (4,8,16,32):
            for _ in range(50):
                x,t=sorted([rng.randint(1,d-1) for _ in range(2)])
                if x==t or eta*x<d or eta*(d-t)<d:
                    continue
                y=rng.choice([-rng.randint(1,4*d),d+rng.randint(1,4*d)])
                S=max(abs(x-y),abs(t-y))
                assert S*eta>=(t-x)*(eta+1)
                m=S//(2*eta+2)
                assert 2*(eta+1)*(t-x+m)<=(2*eta+1)*S
                stats["outside-label shortening tests"]+=1


def largest_grid(bits,step):
    # Maximum consecutive run on a fixed step by binary doubling.
    current=bits
    blocks=[]
    width=1
    while current:
        blocks.append((current,width))
        current &= current >> (step*width)
        width*=2
    length=0
    possible=bits
    for block,width in reversed(blocks):
        new=possible & (block >> (step*length))
        if new:
            length+=width
            possible=new
    return max(0,length-1)*step


def subset_sums():
    small=1.0
    for t in (8,16,32,64,128,256):
        for _ in range(30):
            a=rng.sample(range(1,2*t+1),t)
            bits=1
            for x in a:
                bits|=bits<<x
            v=max(largest_grid(bits,step) for step in range(1,9))
            assert v>=t*t//16
            small=min(small,v/(t*t))
            stats["synthetic subset sums"]+=1
    print("least observed width divided by t^2 at tested steps",small)


def pricing():
    for d in range(3,40):
        for a,b,c,e in combinations(range(d),4):
            old=e-a
            crossed=(c-a)+(c-b)+(e-b)
            assert crossed==old+2*(c-b)>old
            stats["equal-span reversals"]+=1


if __name__=="__main__":
    reversals()
    split_tests()
    subset_sums()
    pricing()
    print("All finite controls passed. No test of physical realizability or asymptotic inputs.")
    for k,v in sorted(stats.items()):
        print(k,v)
