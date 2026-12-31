"""Tutte-Berge reduction checked against direct endpoint choices."""
from itertools import product, combinations
from random import Random
from collections import Counter


def trial(n,links,odd):
    # A bit at i in target means chosen pairs should use i oddly.
    target=odd
    for e in links:
        target^=e
    active={0}
    for e in links:
        choices=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)
                 if e>>i&1 and e>>j&1]
        active={x^y for x in active for y in choices}
    beta=min((t^target).bit_count() for t in active)
    bound=-1000
    for pattern in product(range(3),repeat=len(links)):
        sets=[1<<j for j in range(n)]
        weight=0
        parity=odd
        for u,e in zip(pattern,links):
            if u==1:
                weight+=e.bit_count()-2
            elif u==2:
                weight+=2
                parity^=e
            else:
                m=sum(x for x in sets if x&e)
                sets=[x for x in sets if not x&e]+[m]
        score=sum((parity&y).bit_count()%2 for y in sets)-weight
        bound=max(bound,score)
    assert beta==bound
    return beta


rng=Random(20261231)
results=Counter()
for t in range(1500):
    n=rng.randrange(4,12)
    count=rng.randrange(0,6)
    links=[]
    for i in range(count):
        size=rng.choice(list(range(4,n+1,2)))
        links.append(sum(1<<v for v in rng.sample(range(n),size)))
    odd=rng.randrange(1<<n)
    if odd.bit_count()%2:odd^=1
    results[trial(n,links,odd)]+=1
print("incidence tests by minimum error",sorted(results.items()))

rows=0
for t in range(200000):
    o=2*rng.randint(2,2000)
    k=rng.randint(1,max(1,o-2))
    x=rng.randint(2,(3*o-4)//2)
    if (3*o-4-2*x)%4:continue
    z=rng.randint(0,(3*o-4-2*x)//4)
    h=(3*o-4-2*x)//4-z
    n=o+o-k+h
    m=2*n-2-o//2
    assert 4*n==11*o-4*k-4-4*z-2*x
    j=rng.randint(0,h)
    low=o//2-2*k-2*z-x+4
    if low>min(2*x+2*j+2*z,o/4+1+x/2-j+z):continue
    assert 6*k+10*z+6*x>=o+10
    assert 32*m<=58*n-75
    rows+=1
print("numeric rows",rows)
