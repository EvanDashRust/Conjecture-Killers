"""Finite geometry controls for maximal_damaged_gcd.md."""
from itertools import product
from collections import defaultdict
from random import Random
rng=Random(697)
assert __debug__


def test(stairs):
    n=len(stairs)+1
    x=0;y=2*n+2;R=[(x,y)]
    for s in stairs:
        if s!=2:x+=1
        if s!=1:y-=1
        R.append((x,y))
    assert len(set(R))==n
    seen=set();pick=[]
    for i,(x,y) in enumerate(R):
        if not {x,y}&seen:pick.append(i);seen.update([x,y])
    assert all(x in seen or y in seen for x,y in R)
    cuts={0,n}
    for v in seen:
        loc=[i for i,pair in enumerate(R) if v in pair]
        cuts|={loc[0],loc[-1]+1}
    cut=sorted(cuts)
    assert len(cut)<=2+4*len(pick)
    def annulus(i,j,side,stationary):
        r=defaultdict(list)
        def add(a,b):
            if a!=b and stationary not in (a,b):
                r[a].append(b);r[b].append(a)
        for k in range(i+1,j):add(*R[k])
        for k in range(i,j):
            for col in (0,1):add(R[k][col],R[k+1][col])
        a,b=R[i][side],R[j][side]
        d={a:0};Q=[a]
        for p in Q:
            for v in r[p]:
                if v not in d:d[v]=d[p]+1;Q.append(v)
        return d[b]
    if len(pick)>2:
        assert annulus(pick[0],pick[-1],0,None)>=len(pick)-2
    for i,k in zip(cut,cut[1:]):
        if k-i<3:continue
        common=set(R[i])&set(R[k-1])
        assert len(common)==1
        stationary=common.pop()
        j=k-1
        side=0 if stationary==R[i][1] else 1
        assert annulus(i,j,side,stationary)>=j-i-1
    return len(pick),len(cut)-1


if __name__=="__main__":
    t=0
    for n in range(9):
        for stairs in product(range(3),repeat=n):
            test(stairs);t+=1
    print("all monotone pole sequences through nine pairs",t)
    for n in range(30,301):
        test(rng.choices(range(3),k=n))
    print("long sampled sequences",271)
    assert 1.5*(1-100/2000)>1
    assert test([2]*100)[0]==1
    print("common pole negative control: disjoint matching stays at one")
    print("OK. No validation of the geometric inputs by enumeration.")
