"""Controls for radial_angle_threshold.md."""
from itertools import combinations
from fractions import Fraction
from random import Random

rng=Random(202701021150)
k=0
for a,b,c,d in combinations(range(35),4):
    for r in (1,2):
        p=c-a-r
        q=d-b-r
        w=b-a+d-c-2*r
        assert w-q+p==2*(b-a-r)
        k+=1
l=0
for _ in range(2000):
    m=rng.randrange(100,300)
    labels={x:rng.randrange(m//4) for x in range(m) if rng.randrange(10)}
    current=set(labels)
    covered=set()
    replacements=[]
    while True:
        groups={}
        for x in current:
            groups.setdefault(labels[x],[]).append(x)
        options=[(min(v),max(v),t) for t,v in groups.items() if len(v)>=2]
        if not options:
            break
        a,b,t=rng.choice(options)
        replacements=[(u,v,z) for u,v,z in replacements if v<a or u>b]
        replacements.append((a,b,t))
        covered.update(range(a,b+1))
        current-=covered
        assert covered=={x for u,v,z in replacements for x in range(u,v+1)}
    q=list(map(labels.get,current))+[z for _,_,z in replacements]
    assert len(q)==len(set(q))
    l+=1
for j in range(2,80):
    original=F=Fraction(1,j)
    for depth in range(12):
        theta=original*Fraction(1,10000*2**depth)
        assert F-18*theta > original*Fraction(9,10)
        F-=18*theta
print("PASS  signed chord comparisons=%d  joint retirements=%d" % (k,l))
