"""Run python -B shared_far_fold_check.py. Pure standard library."""
from itertools import combinations,product
from random import Random

rng = Random(911)


def parity():
    total = 0
    for n in range(1,20):
        for q in range(1,10):
            for _ in range(15):
                groups = [rng.randrange(q) for _ in range(n)]
                span = {}
                for i,j in combinations(range(n),2):
                    if groups[i]!=groups[j]:
                        continue
                    v = (1<<i)|(1<<j)
                    while v:
                        p = v.bit_length()-1
                        if p not in span:
                            span[p]=v
                            break
                        v ^= span[p]
                assert len(span)==n-len(set(groups))
                total += 1
    return total


def feet():
    # Two short portions turned around the sole incidence at the
    # intermediate true label. Arbitrary prior overlaps are allowed.
    total = 0
    for _ in range(1000):
        first = rng.sample(range(1,20),rng.randint(0,8))
        second = rng.sample(range(1,20),rng.randint(0,8))
        q = [0,*first,20,21,20,*second,22]
        E = {frozenset(p) for p in zip(q,q[1:])}
        reduced = []
        for v in q:
            if v in reduced:
                reduced = reduced[:reduced.index(v)+1]
            else:
                reduced.append(v)
        assert reduced[0]==0 and reduced[-1]==22 and 21 not in reduced
        assert all(frozenset(p) in E for p in zip(reduced,reduced[1:]))
        assert len(set(reduced))==len(reduced)
        total += 1
    return total


def menus():
    total = 0
    for w in range(5,40):
        for _ in range(120):
            a = rng.randint(2,60)
            e = rng.randint(0,w//3)
            v = [rng.randint(1,w//3)]
            while v[-1]<a+w:
                v.append(v[-1]+rng.randint(1,w))
            values = {x+y+e for x,y in product(range(a,a+w+1),v)}
            assert max(values)-min(values)+1==len(values)
            assert max(values)>=2*min(values)
            assert any(1<<j in values for j in range(2,12))
            total += 1
    return total


if __name__=="__main__":
    print("Shared-label parity ranks",parity())
    print("Short joins with a single incidence",feet())
    print("Real-pair complementary prices",menus())
