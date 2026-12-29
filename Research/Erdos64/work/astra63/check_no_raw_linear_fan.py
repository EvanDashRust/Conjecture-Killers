"""Concrete finite masks and modular classes, not graph realizations."""
from random import Random
from itertools import combinations_with_replacement


def least_power(target):
    return 1 << max(0,(target-1).bit_length())


def check_masks(n, B, C=24):
    K = least_power(2*C+5)
    w = 2048*(n+B+K+C+10)
    R = least_power(8*w)
    Q = 32*R
    rng = Random(79711*n+13*B)
    X = rng.getrandbits(w+2*n)
    Y = rng.getrandbits(w+2*n)
    valid = (1 << w) - 1
    low, high = [], []
    for i in range(1,n+1):
        a = X >> (n-i)
        b = Y >> (n+i)
        low.append(valid & ~a & ~b)
        high.append(valid & a & b)
    tests = 0
    for i,j in combinations_with_replacement(range(n),2):
        for t in range(5,B+1):
            assert bool(low[i] & (high[j] >> (t-4))) == (t != 4+j-i)
            assert bool(low[j] & (high[i] >> (t-4))) == (t != 4+j-i)
            tests += 2
        for t in range(5):
            assert 2*(R-2) + t <= 2*R <= 2*(11*R//8)+t
        assert (19*R//8) + w + 4 + B < Q//8
    print("n",n,"B",B,"w", w,"mask tests", tests)


def check_singletons(n=50000, B=60000, C=24):
    K = least_power(2*C+5)
    tiny = range(K+C+1)
    targets = set()
    p = K
    while p <= B+C:
        targets.update(set(range(p-C,p+C+1)))
        p *= 2
    targets = sorted(t for t in targets if t <= B)
    billed = 0
    for shifts,period in [(tiny,4*K),(targets,7*K)]:
        for a,b in combinations_with_replacement(shifts,2):
            d=a+b-4
            assert d <= 0 or d >= n or d % period
            billed += 1
    print("singleton size",n,"B",B,"C",C,"tests",billed)


if __name__=="__main__":
    for n,B in [(3,7),(5,14),(13,52),(23,27),(33,99)]:
        check_masks(n,B)
    check_singletons()
