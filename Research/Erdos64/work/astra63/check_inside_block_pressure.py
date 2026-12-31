"""Finite threshold and block-exchange examples, independent of order."""
from itertools import product
from random import Random
rng=Random(625)
threshold=0
for _ in range(20000):
    s=[(rng.randint(1,1000),rng.randint(1,40)) for j in range(rng.randint(1,60))]
    p=sum(t for t,a in s)
    J=sum(a for t,a in s)
    keep=[(t,a) for t,a in s if 2*t*J>=a*p]
    assert 2*sum(t for t,a in keep)>=p
    assert 4*J*sum(t*t//a+t for t,a in keep)>=p*p
    threshold+=1

def maxpack(sets):
    vals={0:0}
    for a in sets:
        for old,k in list(vals.items()):
            if not old&a: vals[old|a]=max(vals.get(old|a,0),k+1)
    return max(vals.values())
cases=0
for _ in range(5000):
    def masks(vertices):
        return list({sum(1<<i for i in rng.sample(vertices,rng.randint(3,len(vertices)))) for _ in range(rng.randrange(1,9))})
    main=masks(list(range(9)))
    outside=masks([0,9,10,11,12])+masks([1,13,14,15,16])
    C=maxpack([s for s in main if not s&3])
    P=maxpack(outside+main)
    O=maxpack(outside)
    assert P>=O+C
    # At least C members from the main block in any full optimum.
    cases+=1
tests=0
for A,N in product(range(4,40),range(1,200)):
    n=A*A*4*N
    protected=n//(4*A)
    low=n//(8*A)
    u=(n//A-1-protected-low+A-1)//A
    assert u>=n//(2*A*A) and u-n//(4*A*A)>=N
    tests+=1
print("allocations, articulation systems, cutoff budgets",threshold,cases,tests)
print("PASS threshold arithmetic and finite exchanges only")
