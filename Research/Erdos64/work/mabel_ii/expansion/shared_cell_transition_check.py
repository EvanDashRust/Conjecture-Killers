"""Run python -B shared_cell_transition_check.py. Pure standard library."""
from itertools import product
from random import Random

rng = Random(682)


def cost(state):
    return sum(v+abs(a-state[i-1][1]) for i,(a,b,v) in enumerate(state))


def check_menus():
    cases = changes = 0
    for n in range(2,7):
        for _ in range(32):
            menus = []
            for i in range(n):
                a,b,v = rng.randint(0,5),rng.randint(0,5),rng.randint(2,20)
                menus.append([(a,b,v),(a,b,v+1),
                              (rng.randint(0,5),rng.randint(0,5),rng.randint(2,18)),
                              (rng.randint(0,5),rng.randint(0,5),rng.randint(2,18))])
            best = min(product(*menus),key=cost)
            baseline = cost(best)
            free = range(0,n-1,2)
            assert len(free)>=n/3
            gains = {}
            for i in free:
                current = list(best)
                gains[i] = []
                assert best[i][2]<=min(v for a,b,v in menus[i])+10
                for v in menus[i]:
                    current[i] = v
                    gains[i].append(cost(current)-baseline)
                assert min(gains[i])==0 and gains[i][1]-gains[i][0]==1
            for options in product(range(4),repeat=len(free)):
                current = list(best)
                for i,j in zip(free,options):
                    current[i] = menus[i][j]
                assert cost(current)==baseline+sum(gains[i][j] for i,j in zip(free,options))
                changes += 1
            cases += 1
    return cases,changes


def metric():
    checks = 0
    for a,b,c,d in product(range(12),repeat=4):
        assert abs(abs(a-b)-abs(c-d))<=abs(a-c)+abs(b-d)
        assert abs(abs(a-b)-abs(a-c))<=abs(b-c)
        checks += 1
    A,B,C = {0,10},{0},{10}
    def dist(X,Y):
        return min(abs(x-y) for x in X for y in Y)
    assert dist(B,C)>dist(B,A)+dist(A,C)
    return checks


if __name__=="__main__":
    print("Minimum cycles and independent variations", check_menus())
    print("Fixed-foot inequalities",metric(),"set-distance failure",1)
