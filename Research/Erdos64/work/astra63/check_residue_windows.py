"""Local arithmetic checks. No graph hypotheses are inferred here."""
from itertools import combinations_with_replacement
from math import gcd
from random import Random
from sys import version_info

rng = Random(640027)


def totals(family, mod=None):
    sums = {0}
    for block in family:
        sums = {x+y for x in sums for y in block}
        if mod:
            sums = {x % mod for x in sums}
    return sums


def step(family, index, active, mod):
    history = {0:0}
    cost = 0
    for i,j in enumerate(active, 1):
        b = family[j]
        cost += b[index[j]+1] - b[index[j]]
        r = cost % mod
        if r in history:
            for k in active[history[r]:i]:
                index[k] += 1
            return
        history[r] = i
    raise AssertionError("no colliding prefixes")


def check(family, h):
    direct = sorted(totals(family))
    bottom, top = direct[0], direct[-1]
    gaps = [max([1] + [v-u for u,v in zip(b,b[1:])]) for b in family]
    widths = [b[-1]-b[0] for b in family]
    end = bottom+sum(sorted(widths)[:len(family)-h+1])
    bound = sum(sorted(gaps)[-h:])
    rows = [x for x in direct if (x-bottom)%h == 0]
    j = 0
    for l in range(bottom,end+1):
        while rows[j] < l:
            j += 1
        assert rows[j] <= l+bound-1
    idx = [0]*len(family)
    t = bottom
    steps = 0
    while t < end:
        active = [i for i,b in enumerate(family) if idx[i]+1 < len(b)]
        assert len(active)>=h
        step(family,idx,rng.sample(active,h),h)
        value = sum(b[i] for b,i in zip(family,idx))
        assert value in rows and 0 < value-t <= bound
        assert (value-t)%h==0
        steps+=1
        t=value
    assert t<=top
    return end-bottom+1,steps


def small():
    choices = [tuple([0]+[i+1 for i in range(4) if m>>i & 1])
               for m in range(16)]
    cases = queries = moves = 0
    for size in range(1,6):
        for family in combinations_with_replacement(choices,size):
            for h in range(1,size+1):
                q,s=check(family,h)
                cases+=1
                queries+=q
                moves+=s
    print("small families and moduli",cases,"lower endpoints",queries,
          "advances",moves)


def large():
    tests=queries=steps=0
    for _ in range(4000):
        size=rng.randrange(2,17)
        h=rng.randint(1,size)
        family = [tuple(sorted(rng.sample(range(-23,33),rng.randrange(1,11))))
                  for _ in range(size)]
        for data in (family,[tuple(-x for x in reversed(a)) for a in family]):
            n,s=check(data,h)
            tests+=1
            queries+=n
            steps+=s
    print("translated families including reflections",tests,
          "lower endpoints",queries,"advances",steps)


def sharp():
    ok=0
    for h in range(1,17):
        for d in range(1,23):
            if gcd(d,h)==1:
                vals=totals([range(0,(h+1)*d,d)]*h)
                assert min(t for t in vals if t>0 and t%h==0)==h*d
                ok+=1
        bad=totals([[0]+list(range(1,201,h))]*(h-1))
        assert not any(t and t%h==0 for t in bad)
    print("coprime sharp widths",ok,"shorter-family controls",15)


def correction():
    tests=0
    for h in range(2,39):
        for _ in range(100):
            options=[]
            while len(options)<h-1:
                b=[rng.randint(-200,200) for _ in range(rng.randint(2,5))]
                if gcd(h,*(t-b[0] for t in b))==1:
                    options.append(b)
            assert totals(options,h)==set(range(h))
            tests+=1
    print("full residue corrections",tests)


def cycles():
    # Track every realizable sum by a bitset, independently of the lemma.
    ok=0
    for h in range(1,10):
        for _ in range(7):
            g=3+rng.randrange(8)
            B=16*h*g
            c=rng.randint(0,B//8)
            reach=1<<c
            for i in range(8*h):
                start=rng.randint(0,B//32)
                end=B+rng.randrange(B+1)
                a=[start]
                if i<h-1:
                    a.append(start+1)
                while a[-1]<end:
                    a.append(min(end,a[-1]+rng.randint(1,g)))
                nxt=0
                for x in a:
                    nxt |= reach<<x
                reach=nxt
            t0=rng.randint(1,h)
            t1=t0+h*g
            assert t1<=B//8
            p=1<<((5*h*B//2-1).bit_length())
            assert 5*h*B//2<=p<=5*h*B
            assert any(reach>>(p-t)&1 for t in range(t0,t1+1,h))
            ok+=1
    print("independent exact dyadic sum controls",ok)


if __name__=="__main__":
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    small()
    large()
    sharp()
    correction()
    cycles()
    print("PASS. Finite arithmetic controls only.")
