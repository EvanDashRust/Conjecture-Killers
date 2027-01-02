"""Finite interfaces for shared_rank_arms.md."""
from random import Random
from fractions import Fraction

rng = Random(61312)


def occupancy():
    tested = 0
    for _ in range(1000):
        a,b = rng.randint(1,30),rng.randint(1,30)
        cells = sorted({(rng.randrange(a),rng.randrange(b))
                        for _ in range(rng.randint(1,40))})
        height = {}
        for i,j in cells:
            height[i,j] = 1+max([height[x,y] for x,y in height if x<i and y<j]+[0])
        for h in set(height.values()):
            level = [(i,j) for i,j in cells if height[i,j]==h]
            assert len({i-j for i,j in level})==len(level)
        assert len(cells)<=max(height.values())*(a+b)
        tested += len(cells)
    return tested


def budgets():
    tested = 0
    for t in range(1,100):
        theta = Fraction(t,100)
        for e in range(1,100-t):
            eta = Fraction(e,100)
            rail = 1-eta
            sparse = rail-theta
            assert 0<sparse<rail and theta<1
            assert rail-sparse==theta
            if t==50:
                assert min(1-theta,rail-sparse)==Fraction(1,2)
            tested += 1
    return tested


def thinning():
    for _ in range(1000):
        sizes = [rng.randint(1,1000) for j in range(rng.randint(1,100))]
        retained = [m for m in sizes if 2*len(sizes)*m>=sum(sizes)]
        assert 2*sum(retained)>=sum(sizes)
    return 1000


if __name__=="__main__":
    print("Ordered occupied pairs",occupancy())
    print("Strict scale and bin budgets",budgets())
    print("Thinned support lists",thinning())
