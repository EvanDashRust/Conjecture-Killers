"""Finite numerical controls only. The theorem is analytic."""
from random import Random
from cmath import exp
from math import pi
from collections import Counter

rng = Random(155006)
stats = Counter()
tau = 2j * pi
for _ in range(1000):
    a, b = [rng.randrange(-50000, 50001) for _ in range(2)]
    # A short signed variation z under an arbitrary common translate and two independent large shifts.
    z = rng.randrange(1, 101)
    c = rng.randrange(10**6)
    entries = (a+c, b+c, c, a+b-z+c)
    assert sum(entries[:2]) - sum(entries[2:]) == z
    t = rng.random()
    phi = sum(exp(tau*t*v) for v in entries) / len(entries)
    u = abs(z*t-round(z*t))
    assert 1-abs(phi) + 1e-7 >= u*u/10
    stats["short signed variations"] += 1

for _ in range(300):
    g = rng.randint(1, 8)
    data = [rng.randrange(20) for _ in range(90)]
    residue = data.index(max(data)) % g
    u = rng.random()
    phi = lambda v: sum(p*exp(tau*v*k) for k,p in enumerate(data))
    compressed = sum(p*exp(tau*u*k) for k,p in enumerate(data[residue::g]))
    filtered = sum(exp(-tau*residue*(u+b)/g)*phi((u+b)/g) for b in range(g))/g
    assert abs(compressed-filtered) < 1e-8
    stats["residue transforms"] += 1

for T in (20, 30, 40):
    for _ in range(20):
        S = 1
        # Reachable true sums of the actual four entries, never products of differences.
        shift = 0
        for i in range(120):
            a, b = rng.randint(1,10*T), rng.randint(1,10*T)
            z = rng.randint(1,T)
            menu = [a, b, 0, a+b-z]
            q = min(menu)
            shift += q
            xm = [S << (x-q) for x in menu]
            S = xm[0] | xm[1] | xm[2] | xm[3]
        assert "1" * (50*T) in bin(S)
        stats["ordinary intervals of width >= 50 H - 1"] += 1

for key in sorted(stats):
    print(key, stats[key])
