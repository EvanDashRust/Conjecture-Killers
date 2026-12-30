"""Finite combinatorial tests accompanying no_rate_switches.md."""

from itertools import product, combinations
from random import Random


def coarse_orders():
    n=0
    for y in product(range(6), repeat=6):
        keep=set(range(6))
        for b in (0,2,4):
            early=next((i for i in range(6) if y[i]<b),6)
            targets=[j for j in range(early+1,6) if b<=y[j]<b+2]
            for j in targets:
                assert y[early]<y[j]
            keep.difference_update(targets)
        f={i:min(y[j] for j in keep if j<=i) for i in keep}
        for i in keep:
            assert 0<=y[i]-f[i]<=1
        for i,j in combinations(sorted(keep),2):
            change=(j-i)+abs(y[j]-y[i])
            aligned=(j-f[j])-(i-f[i])
            assert abs(change-aligned)<=2
        n+=1
    print("coarse ordered lists with ties",n)


def closure():
    rng=Random(741)
    records=0
    for _ in range(3000):
        n=rng.randrange(6,100)
        ys=[rng.randrange(n+2,2*n+2) for _ in range(n+2)]
        values=[rng.randrange(1,10000) for _ in range(n+2)]
        proposed=[]
        for i in range(1,n+1):
            candidates=[j for j in range(1,n+1) if i!=j and ys[j]==ys[i] and values[j]<=values[i]]
            if candidates:
                j=min(candidates,key=lambda j:abs(i-j))
                proposed.append((values[i],min(i,j),max(i,j),ys[i]))
        kept=[]
        for v,l,r,y in sorted(proposed,reverse=True):
            if all((b<l or a>r) and h!=y for a,b,h in kept):
                kept.append((l,r,y))
        path=[0]
        for l,r,y in sorted(kept):
            path.extend(range(path[-1]+1,l+1))
            path.extend([y,r])
        path.extend(range(path[-1]+1,n+2))
        assert len(path)==len(set(path))
        assert path[0]==0 and path[-1]==n+1 and len(path)>=3
        for a,b in zip(path,path[1:]):
            if abs(a-b)>1:
                assert ys[min(a,b)]==max(a,b)
        records+=len(kept)
    print("genuine outward-label installations",records)


def parent_switches():
    rng=Random(339)
    count=0
    for odd,n in product((0,1),range(600,1300)):
        # Every old step can take costs 2 and 4 (midpoint 3).
        child=[rng.randrange(1000,1800) for _ in range(n)]
        m=sum(child)+rng.randrange(1,20)*n
        w=3*m
        assert 3*sum(child)>=.95*w and max(child)<.003*m
        R=1<<((2*w//3).bit_length()-1)
        assert w<3*R<=2*w
        shortcut=1 if odd else 2
        total=w+shortcut
        removed=0
        for idx,t in enumerate(reversed(child),1):
            total+=shortcut-3*t
            removed+=t
            if odd and idx%2==0:
                continue
            if total<=R:
                rem=m-removed
                assert abs(R-total)<=rem
                assert (R-total+rem)%2==0
                assert 3*rem>w/4
                assert R-2*max(child)*3<=total
                count+=1
                break
        else:
            raise AssertionError((w,n,odd))
    print("parent switches through a dyadic",count)


def greedy_charge():
    rng=Random(81)
    count=0
    def visit(tasks):
        p=[]
        for a,b in sorted(tasks,key=lambda e:e[0]-e[1]):
            for x,y,C in p:
                if a<=y and b>=x:
                    assert x-(y-x)<=a and b<=y+(y-x)
                    if b-a>=.05*(y-x):
                        break
                    if a<=x or b>=y:
                        assert min(abs(a-x),abs(a-y))<=.05*(y-x)
                        break
                    C.append((a,b))
                    break
            else:
                p.append((a,b,[]))
        mass=0
        first=sum(b-a for a,b,C in p)
        for a,b,C in p:
            mass+=b-a
            if C:
                covered,charge=visit(C)
                if covered<.95*(b-a):
                    mass+=charge
        assert mass<=20*first
        return first,mass
    for _ in range(900):
        n=6000
        starts=rng.sample(range(n-2),250)
        intervals=[(a,a+rng.randrange(1,min(n-a,1<<rng.randrange(1,13)))) for a in starts]
        initial,total=visit(intervals)
        assert initial<=n and total<=20*n
        count+=len(intervals)
    print("interval assignment tests",count)


if __name__=='__main__':
    coarse_orders()
    closure()
    parent_switches()
    greedy_charge()
