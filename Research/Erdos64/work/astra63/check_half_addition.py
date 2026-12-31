"""Check the arithmetic walk proof, including cuts through individual walks."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
from random import Random


def shifts(a, b):
    return {i+j for i in a for j in b}


def middle(c, target, u):
    h = max(c)
    n = target // h - u
    assert n >= 0
    need = target - n*h
    d = {0: ()}
    for _ in range(2*u+1):
        if need in d:
            break
        d = {x+s: old+(s,) for x, old in d.items() for s in c if x+s <= need}
    path = [h]*n+[t for t in d[need] if t]
    assert sum(path) == target
    return path


def congestion(c, a, t):
    h = max(c)
    k = len(c)-1
    g = gcd(*c)
    u = (12*h+k-1)//k
    y = t-(t-a) % g
    assert y-a >= (u+2)*h
    p = c-{0}
    f, n = Counter(x+y for x in p for y in p).most_common(1)[0]
    assert n*(2*h-1) >= k*k
    steps = middle(c, y-a-f, u)
    usage = Counter()
    for x in p:
        if f-x in p:
            q = a+x
            usage[q] += 1
            for r in steps:
                q += r
                usage[q] += 1
            assert y-q == f-x
    assert max(usage.values()) <= 2*u+2
    return y, Fraction(k*k, (2*h-1)*(2*u+2))


def main():
    rng = Random(1610)
    trials = long = examples = 0
    for h in range(1, 11):
        for s in range(h):
            for mid in combinations(range(1, h), s):
                c = set(mid) | {0, h}
                u = (12*h+s)//(s+1)
                t = (u+3+rng.randrange(150))*h+13
                a = rng.randrange(12)
                y, lower = congestion(c, a, t)
                trials += 1
                for _ in range(4):
                    # Derive a genuine hole from the actual complement.
                    a0 = {a} | {rng.randint(0, t) for _ in range(t//2)}
                    a0 -= {y-d for d in c}
                    assert a in a0
                    b0 = set(range(t+1))-{t-d for d in shifts(a0, c)}
                    assert t-y in b0
                    assert t+1-len(a0)-len(b0) >= lower
                    long += 1
    for _ in range(1000):
        u = {rng.randrange(42) for _ in range(18)}
        v = {rng.randrange(42) for _ in range(18)}
        holes = set(range(50))-shifts(u, v)
        if holes:
            t = max(holes)
            c = {t-x for x in holes}
            assert t not in shifts(shifts(u, v), c)
            examples += 1
    print("walk systems", trials, "hole bounds", long)
    print("reflection of a hole set", examples)


if __name__ == "__main__":
    main()
