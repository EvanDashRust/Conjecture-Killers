"""Arithmetic budget controls. No graph realization is assumed."""
from decimal import Decimal, getcontext
from math import log, sqrt
from random import Random

getcontext().prec = 120
rng = Random(20270102)


def check(log_l):
    l = 1 << log_l
    rt = Decimal(l).sqrt()
    w = Decimal(2*l).ln()
    v = (2+w).ln()
    d = 1
    runs = []
    while d <= w*w.sqrt():
        if d >= w.sqrt():
            a = int(rt/(100*(v*d).sqrt()))
            assert a > 0
            runs.append((d, a))
        d *= 4
    runs.reverse()
    initial = 1 + sum(d*a for d, a in runs)
    assert initial <= rt*w
    p = initial
    mass = coding = energy = weighted = seen = crossings = 0
    norm = 0.0
    for d, a in runs:
        low = p-a*d
        assert low >= 1
        lost = {(p-(1 << j))//d for j in range(low.bit_length(), p.bit_length())}
        assert all(0 <= i < a and (p-i*d).bit_length() > (p-(i+1)*d).bit_length()
                   for i in lost)
        if a < 500000:
            assert lost == {i for i in range(a)
                            if (p-i*d).bit_length() > (p-(i+1)*d).bit_length()}
        crossings += len(lost)
        mass += p*a-d*a*(a-1)//2
        coding += a*d.bit_length()
        energy += a*a*d
        weighted += d*(seen*a+a*(a+1)//2)
        seen += a
        p = low
        q = log(2+d+float(w))
        norm += (a-len(lost))/float(rt)*min(d, q+sqrt(d*q))/float(v)
    assert p == 1 and mass+1 == weighted+seen+1 <= l
    assert energy <= 2*weighted
    assert coding**2 <= 12*energy
    assert crossings <= log_l
    assert .001 < norm < .1
    return len(runs), norm


def generic():
    for _ in range(2000):
        exps = [rng.randint(0, 60) for _ in range(rng.randint(1, 300))]
        weights = [rng.randint(1, 100000) for _ in range(61)]
        weighted = sum(i*(1 << k) for i, k in enumerate(exps, 1))
        energy = sum(exps.count(k)**2 * (1 << k) for k in range(61))
        assert energy <= 2*weighted
        assert sum(k+1 for k in exps)**2 <= 12*energy
        q = sum(x*x << (60-k) for k, x in enumerate(weights))
        assert sum(weights[k] for k in exps)**2 * (1 << 60) <= q*energy
    print("Arbitrary weighted Cauchy and unary codes", 2000)


if __name__ == "__main__":
    generic()
    print("log2 L, classes, kept cost divided by sqrt(L) V")
    for j in (48, 56, 64, 100, 200, 400, 800, 1500):
        n, ratio = check(j)
        print(j, n, f"{ratio:.7f}")
