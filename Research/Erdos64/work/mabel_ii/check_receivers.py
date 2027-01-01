"""Finite controls for receiver_return and long_padding.

The cycles here are literal positive-length visits in test networks. No
order-minimality or high expansion of the test networks is presumed.
"""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import gcd
from random import Random


rng=Random(324918321)
cnt=Counter()


def subset(H,dyadic,powers):
    assert len(powers)==H
    assert dyadic%H
    sums={0:()}
    for i,a in enumerate(powers):
        assert dyadic%gcd(2*a,H)==0
        more={(x+2*a)%H:w+(i,) for x,w in sums.items()}
        assert more.keys()-sums.keys()
        sums.update(more)
        if dyadic%H in sums:
            z=sums[dyadic%H]
            assert z and len(set(z))==len(z)
            assert (2*sum(powers[j] for j in z)-dyadic)%H==0
            return z
    raise AssertionError


def exact_controls():
    for H in range(3,16):
        if not H&(H-1):
            continue
        for powers in combinations_with_replacement((1,2,4,8,16),H):
            for D in (64,128,256,512):
                ans=subset(H,D,powers)
                # independently enumerate all subset sums by bitset on Z
                bits=1
                for i in powers:
                    bits|=bits<<(2*i)
                assert any((bits>>j)&1 for j in range(D%H,bits.bit_length(),H))
                cnt["ordered multiset tests"]+=1
                cnt["use at least three labels"]+=len(ans)>=3
                cnt["use different powers"]+=len({powers[i] for i in ans})>=2
    # Failure controls: if one label may only be visited once, 2*a may
    # generate the full group without the target being in the subset sums.
    assert gcd(2,7)==1 and 4%7 not in (0,2)
    # Repeating one station instead of taking opposite approaches can miss.
    assert (1+1+2+2-4)%7 and (1-1+2+2-4)%7==0


def closure():
    # Distinct physical link passages along one rail. Adjust gaps between
    # left and right stations so that their true coordinates agree mod H.
    # Short connectors and the final prescribed return have private interiors.
    for H in range(3,26):
        if not H&(H-1):
            continue
        for _ in range(24):
            D=8192
            powers=rng.choices((1,2,4,8,16,32),k=H)
            used=subset(H,D,powers)
            assert len(used)<H
            allowance=[0,H//2] if H%2==0 else [0]
            root=rng.choice(allowance)
            rail=0
            legs=[]
            label_base=100000
            edges=set()
            for v in used:
                phi1,phi2=rng.choices(allowance,k=2)
                # Pick anchor positions with the promised potential and a
                # private full link of length 2H on either side.
                rail+=H+(root+phi1-rail)%H
                left=rail
                i=left+rng.randrange(1,2*H)
                rail+=3*H
                rail+=H+(root+phi2-rail)%H
                right=rail+2*H
                j=right-H+(i-right)%H
                assert 0<right-j<2*H and (i-j)%H==0
                assert (i-left+phi1-i+root)%H==0
                assert (right-j+phi2-root+j)%H==0
                rail=right+H
                a=powers[v]
                legs.append((left,i,label_base+v,j,right,a,phi1,phi2))
            assert rail<label_base
            trail=[legs[0][0]]
            fresh=label_base+H
            for k,(l,i,v,j,r,a,pl,pr) in enumerate(legs):
                assert trail[-1]==l
                trail.extend(range(l+1,i+1))
                trail.extend(range(fresh,fresh+a-1))
                fresh+=a-1
                trail.append(v)
                trail.extend(range(fresh,fresh+a-1))
                fresh+=a-1
                trail.extend(range(j,r+1))
                nxt=legs[(k+1)%len(legs)]
                residue=(pr+nxt[6])%H
                if k<len(legs)-1:
                    length=H+residue
                else:
                    length=D-len(trail)+1
                    assert length>0 and length%H==residue
                trail.extend(range(fresh,fresh+length-1))
                fresh+=length-1
                trail.append(nxt[0])
            assert len(trail)==D+1 and len(set(trail))==D and trail[0]==trail[-1]
            assert set(x-label_base for x in trail if label_base<=x<label_base+H)==set(used)
            for x,y in zip(trail,trail[1:]):
                edge=min(x,y),max(x,y)
                assert edge not in edges and x!=y
                edges.add(edge)
            assert len(edges)==D
            cnt["literal power cycles"]+=1
            cnt["actual labels"]+=len(used)


def collision_test():
    # Use powers up to R/4. R is strictly greater than twice any offer.
    for e in range(2,11):
        R=1<<e
        for u in range(e-1):
            for v in range(e-1):
                a,b=1<<u,1<<v
                for gap in range(1,R+1):
                    joint={a,R-a}&{gap+b,gap+R-b}
                    assert len(joint)<=1
                    if joint:
                        p=gap+a+b
                        assert p&(p-1)==0 and 4<=p<=R
                        cnt["actual price hits"]+=1
                    cnt["two-entry tests"]+=1
    for _ in range(1000):
        R=1<<rng.randint(2,8)
        m=rng.randint(40,300)
        positions=rng.sample(range(m),rng.randint(m//2,m))
        match={}
        # consecutive entries of a shuffled list make arbitrary conflicts
        for x,y in zip(positions[::2],positions[1::2]):
            match[x],match[y]=y,x
        menu={x:1<<rng.randrange(R.bit_length()-2) for x in positions}
        bucket=defaultdict(list)
        for x,a in menu.items():
            for z in (x+a,x-a+R):
                if match.get(x) not in bucket[z]:
                    bucket[z].append(x)
        retained=sum(map(len,bucket.values()))
        assert 2*retained>=3*len(menu)
        prices=defaultdict(list)
        used=Counter()
        for values in bucket.values():
            for x,y in zip(values[::2],values[1::2]):
                assert x!=y and match.get(x)!=y
                used[x]+=1
                used[y]+=1
                p=abs(x-y)+menu[x]+menu[y]
                assert 4<=p<=R and p&(p-1)==0
                prices[p].append((min(x,y),max(x,y)))
        assert retained-len(bucket)<=2*sum(map(len,prices.values()))
        assert max(used.values(),default=0)<=2
        assert sum(prices)<2*R
        for p,intervals in prices.items():
            while intervals:
                x,y=intervals[0]
                bad={match.get(x),match.get(y)}
                keep=[(a,b) for a,b in intervals if
                      (b<x or a>y) and a not in bad and b not in bad]
                assert len(intervals)-len(keep)<=2*(2*p+1)+4
                intervals=keep
                cnt["greedy disjoint choices"]+=1
            cnt["per-price selections"]+=1


def expansion_controls():
    # Quarter-rate pruning with either deleted sites or edges. A small
    # example can have f>n/(100t). Test all first-crossing inequalities
    # directly on rational data satisfying the proof's premise instead.
    for a in range(1,25):
        for b in range(a,26):
            n=100*b
            f=a
            prior=4*b//3
            for u in range(n//2+1,n//2+prior+1):
                # boundary h satisfies (b+a)h>=a(n-u), 4b*h<=4bf+au
                assert 4*b*a*(n-u)>(a+b)*(4*b*f+a*u)
                cnt["first-crossing bounds"]+=1
    # Include constants separately from orders. The two loss comparisons
    # at the common t^16 L^18 denominator have log slack.
    assert (9+6+1,13+1+3)==(16,17)
    assert 9+1+1<16 and 13+1<18
    assert 4+2==6 and 1+1<3
    assert 5+2==7 and 6+2<10


if __name__=="__main__":
    exact_controls()
    closure()
    collision_test()
    expansion_controls()
    for k,v in sorted(cnt.items()):
        print(k,v)
