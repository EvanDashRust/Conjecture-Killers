"""Finite accounting controls for matched_expansion_labels.md (standard Python)."""
from random import Random
from fractions import Fraction
from collections import Counter

rng = Random(60145)
tests = Counter()


def add(g, u, v):
    g[u] |= 1 << v
    g[v] |= 1 << u


def rate(g):
    masks = [0] * (1 << len(g))
    f = Fraction(1)
    for x in range(1, len(masks)):
        a = x & -x
        masks[x] = masks[x-a] | g[a.bit_length()-1]
        if 2*x.bit_count() <= len(g):
            tests["small cuts"] += 1
            b = (masks[x] & ~x).bit_count()
            if b*f.denominator < x.bit_count()*f.numerator:
                f = Fraction(b, x.bit_count())
    return f


def matched(g, pairs):
    avail = list(pairs)
    rng.shuffle(avail)
    Y, W = set(), set()
    for y, w in avail:
        if y not in Y and w not in W:
            Y.add(y)
            W.add(w)
    assert all(y in Y or w in W for y, w in avail)
    f = rate(g)
    h = list(g) + [0]*len(Y)
    ids = {y: len(g)+i for i, y in enumerate(sorted(Y))}
    for y, w in avail:
        if y in ids:
            add(h, ids[y], w)
        else:
            tests["omitted incidences"] += 1
    new_rate = rate(h)
    assert new_rate >= f/(2+3*f)
    assert new_rate >= min(4*f, 1)/12
    if new_rate < f/3:
        tests['failures of uncapped f/3'] += 1
    tests["restored graphs"] += 1


if not __debug__:
    raise RuntimeError("enable assertions")
for n in range(2,6):
    g = [0]*n
    for j in range(n-1):
        add(g,j,j+1)
    for q in range(1 << (2*n)):
        matched(g, [(y,w) for y in range(2) for w in range(n)
                    if q >> (n*y+w) & 1])
for _ in range(800):
    n = rng.randint(4,8)
    g = [0]*n
    for i in range(1,n):
        add(g,i,rng.randrange(i))
        for j in range(i):
            if rng.random() < .3:
                add(g,i,j)
    matched(g, [(y,w) for y in range(5) for w in range(n) if rng.random()<.37])

# Simulate the last pruning step and the earlier cumulative bounds.
for _ in range(16000):
    n = rng.randint(10**5,10**8)
    a = Fraction(rng.randint(1,10000),10000)
    f = int(a*n*rng.random()/100)
    u = rng.randint(0,int(4*f/(3*a)))
    v = (n-f-u)//2
    bound = f+a*(u+v)/4
    if 2*(u+v)>n:
        tests["crossing checks"] += 1
        assert u+v < Fraction(51,100)*n
        assert bound < Fraction(14,100)*a*n
        assert n-u-v-bound > Fraction(35,100)*n
    assert a*u/4 <= Fraction(f,3)
    assert f+u+f+a*u/4 <= 4*f/a
    tests["prune inequalities"] += 1

# Check the layer cake and double charging for arbitrary volume assignments.
for _ in range(8000):
    n = rng.randint(8,100)
    edges = {tuple(sorted(rng.sample(range(n),2))): rng.randrange(32)
             for _ in range(2*n)}
    B = rng.choice([0,1,4,8,15,30,31,37])
    E = {rng.randrange(n) for _ in range(n//15)}
    t = [0]*n
    for (x,y),v in edges.items():
        t[x] = max(t[x],v)
        t[y] = max(t[y],v)
    F = E | {x for x in range(n) if t[x]>B}
    missing = F | set(rng.sample(range(n),rng.randint(0,n//4)))
    old = sum(x in E or v>j for j in range(B) for x,v in enumerate(t))
    retained = sum(v for (x,y),v in edges.items() if {x,y}-missing)
    assert old <= B*len(missing)+2*retained
    assert old <= B*len(E)+2*sum(min(v,B) for v in edges.values())
    tests["volume instances"] += 1
for k,v in sorted(tests.items()):
    print(k, v)
