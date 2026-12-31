"""Finite arithmetic controls for apex_tiles.md; independent of graph data."""
from itertools import product
from functools import reduce
from math import gcd
from random import Random

assert __debug__
rnd = Random(681)

# For every primitive non-singleton subset of 0..J including zero, test
# residue growth on every nonempty proper set mod a.
residue = 0
for J in range(2,9):
    family = []
    for mask in range(1,1<<J):
        a = [0]+[i+1 for i in range(J) if mask>>i&1]
        if reduce(gcd,a)==1:
            family.append(a)
    for A in family:
        for q in range(2,J+1):
            for m in range(1,(1<<q)-1):
                old = [i for i in range(q) if m>>i&1]
                new = {(x+y)%q for x in old for y in A}
                assert len(new)>len(old)
                residue += 1
print("strict primitive residue increases",residue)

def sums(sets):
    mask = 1
    for S in sets:
        nxt = 0
        for a in S:
            nxt |= mask << a
        mask = nxt
    return mask

trials=0
for J in range(2,42):
    for _ in range(8):
        data = []
        for i in range(40*J):
            d=rnd.randrange(max(1,J//4),J+1)
            S={0,d}
            while reduce(gcd,S)!=1:
                S.add(rnd.randrange(1,d+1))
            data.append(S)
        a,b=data[:20*J],data[20*J:]
        x=sums(a)
        y=sums(b)
        assert 1+sum(map(max,a))-x.bit_count()<=J*J
        assert 1+sum(map(max,b))-y.bit_count()<=J*J
        lo=2*J*J
        hi=sum(map(max,data))-lo
        assert hi>lo
        width=hi-lo+1
        assert (sums(data)>>lo)&((1<<width)-1)==(1<<width)-1
        trials+=1
print("near-hull interpolation trials",trials)

# Compare variable armed endpoints to cumulative references at fixed
# phases, using real segment counts on the intervening path.
checks=0
for g in range(1,2000):
    v=g&-g
    for _ in range(15):
        c1=1<<rnd.randrange(0,18)
        if 2*c1%v:
            continue
        c2=c1
        while (2*c2-c1)%g==0 and c2<10**8 and rnd.randrange(2):
            c2 *= 2
        l1=rnd.randrange(g+1,g+500)
        d1=l1-g*rnd.randrange(l1//g+1)
        r1=rnd.randrange(l1+1)
        middle=rnd.randrange(1,10**5)
        x1=rnd.randrange(10**5)
        x2=x1+d1+middle
        r2=(x1+r1-x2)%g+g*rnd.randrange(5)
        direct=c1+(l1-r1)+middle+r2+c2
        assert direct==x2-x1+(l1-d1)-r1+r2+c1+c2
        assert (direct-2*c1)%g==0
        odd=g//v
        val=1
        for j in range(1,odd+1):
            val=(val*2)%odd
            if val==1%odd:
                break
        assert pow(2,j,g)*2*c1%g==direct%g
        checks+=1
print("endpoint residue and return-period checks",checks)

# Relative placement and hitting a prescribed power using eligible scales.
spacings=0
for L in (32,64,160):
    D=1<<L
    for i,j in product(range(1,12),repeat=2):
        c0=2**i
        invrho=2**j
        K=2**20*c0*invrho
        h=4*D//K
        if not h:
            continue
        for a,b in product((0,h-1),repeat=2):
            gap=(K//4-2)*h+b-a
            assert D-3*h<=gap<=D-h
            assert 3*h < D//(8*c0*invrho)
            spacings+=1
print("target positioning bounds",spacings)
print("OK; finite controls only, no check of the upstream graph theorems")
