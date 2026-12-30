"""Direct order and layout tests for mixed_power_tripods.
The checks do not certify an asymptotic estimate.
"""
from random import Random
from itertools import product

def seg(rail, x, y):
    step = 1 if x <= y else -1
    return [(rail, j) for j in range(x, y + step, step)]

def check_tracks():
    count = 0
    X = lambda x,y: seg("X", x, y)
    Y = lambda x,y: seg("Y", x, y)
    for rf, rg, rh, ug, vf, vh in product((1,2),(3,4),(5,6),(1,2),(14,15),(16,17)):
        vals = set()
        for rj, uj, price in product((7,8,9), range(3,14), (2,3,4,5)):
            J = [("j",r) for r in range(1,price)]
            one = [X(0,rf) + ["f"] + Y(vf,20),
                   Y(0,uj) + J + X(rj,12)]
            two = [X(0,rf) + ["f"] + Y(vf,uj) + J + X(rj,12),
                   Y(0,ug) + ["g"] + X(rg,rh) + ["h"] + Y(vh,20)]
            for left,right in (one,two):
                assert len(set(left+right))==len(left)+len(right)
            vals.add(sum(map(len,one))-sum(map(len,two))-2*uj)
            count += 1
        assert len(vals)==1
    return count

def check_coverage():
    rng = Random(20261230)
    cnt, folded = 0,0
    for _ in range(1500):
        n = rng.randrange(5,60)
        a = sorted(rng.sample(range(1,6*n),n))
        c = sorted(rng.randrange(1, n//2+2) for i in range(n))
        for flip in (False,True):
            b = [rng.randrange(v+1,6*n+3) if not flip else rng.randrange(v) for v in a]
            feet = sorted(set(c))
            spans = []
            for f in range(n):
                if not flip:
                    g=max(i for i in range(n) if a[i]<b[f])
                    if c[f]<c[g]:
                        spans.append((c[f],c[g],a[g],b[f],g,f))
                else:
                    g=min(i for i in range(n) if a[i]>b[f])
                    if c[g]<c[f]:
                        spans.append((c[g],c[f],b[f],a[g],f,g))
            covered=lambda z,S:any(l<z<r for l,r,*_ in S)
            holes=[z for z in feet if not covered(z,spans)]
            for parity in (0,1):
                selected=holes[parity::2]
                for z,w in zip(selected,selected[1:]):
                    assert max(b[i] for i in range(n) if c[i]==z) < min(
                        b[i] for i in range(n) if c[i]==w)
            sigs=[]
            for z in feet:
                if z in holes:
                    continue
                x=min(a[i] for i in range(n) if c[i]==z)
                if not flip:
                    y=max(b[i] for i in range(n) if c[i]<z)
                    assert y>x
                    sigs.append(y+z)
                else:
                    y=max(c[i] for i in range(n) if b[i]<x)
                    assert y>z
                    sigs.append(x+y)
            assert all(s<t for s,t in zip(sigs,sigs[1:]))
            needed=set(feet)-set(holes)
            for i in reversed(range(len(spans))):
                trial=spans[:i]+spans[i+1:]
                if all(covered(z,trial) for z in needed):
                    spans=trial
            colors=[[] for _ in range(4)]
            for row in sorted(spans):
                for group in colors:
                    if not group or group[-1][1]<row[0]:
                        group.append(row)
                        break
                else:
                    raise AssertionError("four colours insufficient")
            for group in colors:
                for parity in (0,1):
                    subset=group[parity::2]
                    for i, (l,r,x,y,_,_) in enumerate(subset):
                        assert l<r and x<y
                        if i:
                            assert subset[i-1][3]<x
                        for j in range(n):
                            if l<c[j]<r:
                                assert not any(s[2]<=a[j]<=s[3] for s in subset)
                                folded+=1
            cnt+=1
    return cnt,folded

def check_displacement():
    rng=Random(218)
    total=0
    for _ in range(2500):
        n=rng.randrange(24,180)
        left=rng.sample(range(3*n),n)
        records=[]
        for i in range(n):
            b=left[i]
            while b==left[i]:
                b=rng.randrange(3*n)
            c=rng.randrange(rng.randrange(1,3*n)+1)
            records.extend([(left[i],c,2*i),(b,c,2*i+1)])
        ax=sorted(records,key=lambda r:(r[0],-r[1],r[2]))
        ay=sorted(records,key=lambda r:(r[1],-r[0],-r[2]))
        for rev in range(2):
            xp={t[2]:i for i,t in enumerate(ax)}
            yp={t[2]:i for i,t in enumerate(ay)}
            d=max(abs(xp[j]-yp[j]) for j in xp)
            if max(yp[j]-xp[j] for j in xp)==d:
                break
            ax.reverse();ay.reverse()
        if d<32:continue
        s=next(xp[j] for j in xp if yp[j]-xp[j]==d)
        assert all(abs(xp[2*j]-xp[2*j+1])<=3*d for j in range(n))
        choices=[j for j in xp if xp[j]>s and yp[j]<s+d]
        assert len(choices)>=d
        keep={j//2 for j in choices[:d]}|{ax[s][2]//2}
        assert 2*(len(keep)-1)>=d-1
        ids=[i for i in xp if i//2 in keep]
        assert all(abs(xp[i]-s)<=6*d and abs(yp[i]-s)<=6*d for i in ids)
        total+=1
    return total

if __name__=="__main__":
    print("two_track_layouts",check_tracks())
    print("coverage_orders_freed_tips", *check_coverage())
    print("large_displacement_blocks",check_displacement())
