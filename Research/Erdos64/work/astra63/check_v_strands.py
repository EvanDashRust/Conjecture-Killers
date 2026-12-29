"""Finite local controls for v_strands.md, v_blocked_strands.md and v_growth.md."""
from itertools import combinations, product
from collections import Counter


def hit(a,b,t):
    low=a[0]+b[0]+t
    high=a[1]+b[1]+t
    return max(4,1<<(low-1).bit_length())<=high


def arms():
    V=[(1,1)]
    for l in range(2,137):
        V.append((l,2*l+1 if l==2 else 2*l if l==3 else 2*l-1))
    n=0
    for a,b in product(V,repeat=2):
        if not hit(a,b,1):
            assert a[0]%2==b[0]%2
            if a!=b or a[0]>1:
                assert all(hit(a,b,t) for t in range(2,9))
        if not hit(a,b,2):
            assert a[0]%2!=b[0]%2
            assert all(hit(a,b,t) for t in range(4,9))
        assert hit(a,b,1) or hit(a,b,5) or a==b==(1,1)
        n+=1
    print("arm pair tests",n)
    V.append((2,3))
    assert all(hit(x,y,1) or hit(y,z,1) or hit(x,z,2) for x,y,z in product(V,repeat=3))
    print("three-site station tests",len(V)**3)


def residues():
    # The possible residues of the sum of lows at distances 1..4.
    # The power at distance one can be 2.
    good={1:{0,2},2:{3},3:{2,3},4:{1,2}}
    for pattern in [(1,1),(1,2,1),(2,2,2)]:
        positions=[0]
        for x in pattern:
            positions.append(x+positions[-1])
        trials=0
        for c in product(range(4),repeat=len(positions)):
            assert any(d<=4 and (c[i]+c[j])%4 not in good[d]
                       for i,j in combinations(range(len(c)),2) for d in [positions[j]-positions[i]])
            trials+=1
        print("forbidden gap word", pattern,trials)

def bad_ring(word, omit=()):
    positions=[]
    loc=0
    for w in word:
        positions.extend(range(loc+1,loc+w))
        loc+=w
    positions=[i for i in positions if i not in omit]
    d={min(abs(i-j),loc-abs(i-j)) for i,j in combinations(positions,2)}
    if loc in (4,8,16):
        return True
    if 6<=loc<=10 and 2 in d:
        return True
    if 1 in d and loc==7:
        return True
    # no 3 consecutive marks, no 1,2,1 or 2,2,2
    for x in positions:
        for z in [(0,1,2),(0,1,3,4),(0,2,4,6)]:
            if max(z)<loc and all((x+j)%loc in positions for j in z):
                return True
    return False


def pairs():
    out=Counter()
    for g in range(3,11):
        for p,q,a,b in product(range(1,4),range(1,4),range(4),range(4)):
            if not a+b or (a+b+q-p)%g:
                continue
            if bad_ring([p,a,q,b]):
                continue
            out[p,q,g]+=1
            assert p!=2
            if p==3:
                assert (q,a,b)==(1,1,1)
            if q==3:
                assert p==1 and max(a,b)<=1
            if p==q==1:
                assert a+b in (3,4)
    print("locally surviving parallel rules",sum(out.values()),len(out))
    out=set()
    for m in range(2,7):
        for x in range(1,m):
            if max(x-1,m-1-x)>2: continue
            for p in range(1,4):
                for g in range(3,11):
                    if (m-p)%g or bad_ring([m,p],(x,)):
                        continue
                    out.add((m,p,g,x))
    print("single exceptional parallel residues",sorted(out))
    assert {(m,p,g) for m,p,g,x in out}=={(4,1,3)}

def rigidity():
    for s in (1,2):
        g=4
        for a,b in product(range(1,4),repeat=2):
            if (a-b-2*s)%g==0:
                assert bad_ring([a,b]+[2]*s)
    print("shared-terminal exposure verified")
    good=[]
    for g in range(3,9):
        for p in (2,3):
            if 2*p%g:continue
            for a,b in product(range(1,4),repeat=2):
                if (a-b-p)%g==0 and not bad_ring([a,b,p]):
                    good.append((g,p,a,b))
    print("real end-band possibilities",good)
    assert good==[(3,3,1,1)]


if __name__=="__main__":
    assert __debug__
    arms()
    residues()
    pairs()
    rigidity()
