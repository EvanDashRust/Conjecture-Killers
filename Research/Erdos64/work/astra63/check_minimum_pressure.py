"""Finite combinatorial identities in all_minimum_pressure.md and
minimum_giant_matching.md. Masks, choices and counts are numerical only.
"""
from itertools import permutations
from collections import Counter
from random import Random

R=Random(640637)
stats=Counter()


def parity():
    for _ in range(4000):
        target=R.randrange(2)
        D=R.randint(10,30000)
        m=R.randint(1,12)
        offsets=[R.randint(1,100) for _ in range(m)]
        data=[]
        for dv in offsets:
            a=[R.randint(1,100) for _ in range(R.randint(1,14))]
            t=sum(a)+R.randint(0,100)
            y=[q+R.randint(0,200) for q in a]
            data.append((dv,t,a,y))
        original=sum(w for *_,y in data for w in y)
        for _,_,_,y in data:
            if len(y)%2==0:y.remove(min(y))
        if len(data)%2==0:
            remove=min(range(len(data)),key=lambda k:sum(data[k][-1]))
            del data[remove]
        actual=D
        kept=0
        for dv,t,a,y in data:
            temp=t
            for e in a[:len(y)]:
                theta=(target-(D-dv+t-e))%2
                temp+=theta-e
            actual+=temp-dv
            kept+=sum(y)
        assert actual%2==target and 4*kept>=original
        stats['odd branch and term lifts']+=1


def orientation():
    for n in range(2,10):
        # End-to-end P has vertices 0,...,2n-1. Distinct long arms
        # have one private extra vertex in this unweighted topology test.
        over=[(i,n+i) for i in range(n)]
        for k in range(1,n+1,2):
            W=[]
            for j in range(k):
                W.extend(over[j] if j%2==0 else reversed(over[j]))
            W.extend(range(n+k,2*n))
            assert W[0]==0 and W[-1]==2*n-1 and len(set(W))==len(W)
            assert all(abs(a-b) in (1,n) for a,b in zip(W,W[1:]))
            assert sum(abs(a-b)==n for a,b in zip(W,W[1:]))==k
            stats['increasing odd prefixes']+=1
        if n%2==0:
            walk=[n]
            for i in range(1,n):
                x,y=over[i]
                walk.extend((y,x) if i%2 else (x,y))
            walk.extend(range(n,n+1))
            assert walk[0]==walk[-1]
            assert len(set(walk[:-1]))==len(walk)-1
            assert all(abs(a-b) in (1,n) for a,b in zip(walk,walk[1:]))
            assert sum(abs(a-b)==n for a,b in zip(walk,walk[1:]))==n-1
            stats['crossing cycles']+=1
        nested=[(i,2*n-1-i) for i in range(n)]
        walk=[]
        for i,(x,y) in enumerate(nested):
            walk.extend((x,y) if i%2==0 else (y,x))
        assert len(set(walk))==len(walk)
        assert all(abs(a-b)==1 for a,b in zip(walk[1::2],walk[2::2]))
        stats['nested paths']+=1
    for n in range(1,9):
        for order in permutations(range(n)):
            a=[]
            for j,w in enumerate(order):
                a.append(1+max([0]+[a[i] for i in range(j) if order[i]<w]))
            assert all(order[i]>order[j] for j in range(n) for i in range(j) if a[i]==a[j])
            stats['ordered matching partitions']+=1


def descents():
    for _ in range(10000):
        root=R.randint(1000,100000000)
        value=root
        spent=0
        off=0
        while value>1:
            best=R.randint(1,value-1)
            use=R.randrange(2)
            if use and best<value-1:
                other=R.randint(1,min(best,value-best))
                off+=value
                value=other
            else:
                spent+=value-best
                value=best
        assert spent<root and off<=2*root
        stats['stabbed-edge descents']+=1


def intervals():
    # Test the numerical overlap after the supplied endpoint loss,
    # including menus whose individual upper bound is below twice
    # their minimum and independently changing rail costs.
    for _ in range(500):
        D=R.randint(100,10000)
        e=R.randint(1,10)*D
        a=b=0
        prev=first=None
        for k in range(1,1000):
            q=R.randint(D,2*D-1)
            a+=q-R.randint(D//10,D//3)
            b+=q
            if k%2:
                c=R.randrange(D)
                l,r=a+e+c,b-e+c
                if r-l>=10*D:
                    if prev is not None: assert max(prev[0],l)<=min(prev[1],r)
                    if first is None:first=l
                    prev=(l,r)
        assert first is not None and 2*first<=prev[1]
        stats['changing-cost overlaps']+=1


def clusters():
    for _ in range(2000):
        n=R.randint(2,55)
        rights=sorted(R.sample(range(2*n,10*n),n))
        # Insert many possible breaks while keeping x_i<y_i.
        left=[]
        for i in range(n):
            lo=left[-1]+1 if left else 0
            hi=rights[i]-1
            L=[a for a in range(lo,hi+1) if a not in rights]
            if not L:break
            left.append(R.choice(L))
        n=len(left)
        if n<2:continue
        groups=[]
        k=0
        while k<n:
            j=k+1
            while j<n and left[j]<rights[k]:j+=1
            groups.append(list(range(k,j)))
            k=j
        for i in range(len(groups)-2):
            assert rights[groups[i][-1]]<left[groups[i+2][0]]
        mass=lambda gg:sum(len(g)-(1-len(g)%2) for g in gg)
        sub=max([groups[::2],groups[1::2]],key=mass)
        assert 4*mass(sub)>=n
        used=[]
        for g in sub:
            for t in range(1,len(g)+1,2):
                prior=used.copy()
                used=[k for k in used if k not in g]+g[:t]
                assert set(prior)<=set(used) and len(used)-len(prior) in (1,2)
                visits=[]
                for group in sub:
                    kept=[w for w in group if w in used]
                    if not kept:continue
                    for a,b in zip(kept[::2],kept[1::2]):
                        visits.extend([(left[a],rights[a]),(rights[b],left[b])])
                    visits.append((left[kept[-1]],rights[kept[-1]]))
                rail=[(visits[i][1],visits[i+1][0]) for i in range(len(visits)-1)]
                rail.extend([(0,visits[0][0]),(visits[-1][1],10*n+2000)])
                rail.sort()
                assert all(a<=b for a,b in rail)
                assert all(b<c for (a,b),(c,d) in zip(rail,rail[1:]))
                stats['cluster stages']+=1


if __name__=='__main__':
    parity()
    orientation()
    descents()
    intervals()
    clusters()
    for label in sorted(stats):print(label,stats[label])
