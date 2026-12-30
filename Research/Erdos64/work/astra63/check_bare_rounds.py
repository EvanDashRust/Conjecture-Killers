"""Arithmetic checks for the decreasing blocks of degree thresholds."""
from random import Random
rng = Random(640506)
tests = 0
for w in (1, 3, 5, 8, 15, 16, 64):
    for B in (2, 3, 5, 8, 32, 51, 100, 256, 1023):
        t = (4*B-1).bit_length()
        g = (512*B*w-1).bit_length()
        m = 128*w
        F = t*(m+g)
        assert 2**t >= 4*B
        high = F
        mass = 1
        for stage in range(t):
            low = high-m+1
            assert 1 <= low <= high <= F
            # mass is measured in units n/2**(F+g).
            assert mass*2**high <= 3*2**F
            assert mass*2**high*16*w*2*B <= 2**(F+g)
            mass += 2**(F+g-low)
            assert mass*4*B <= 2**(F+g)
            high = low-g-1
            tests += 1
print("threshold block endpoints", tests)
runs = 0
for m in (4, 8, 16, 32, 64):
    for _ in range(200):
        ds = [rng.randrange(2, 1 << rng.randint(2, 10)) for _ in range(60)]
        cutcosts = [2**j*sum(1 for d in ds if d>2**j) for j in range(1, m+1)]
        assert m*min(cutcosts) <= sum(cutcosts) <= 2*sum(ds)
        runs += 1
print("harmonic cut checks", runs)
