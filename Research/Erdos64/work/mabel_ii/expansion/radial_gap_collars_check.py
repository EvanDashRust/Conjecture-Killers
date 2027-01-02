"""Small finite controls of the compact-component gap proof."""
from itertools import combinations
from random import Random

rng = Random(44153)
routes = 0
for m in range(20, 130):
    for _ in range(40):
        d = rng.randint(2, m // 6)
        c = rng.randint(2*d, m-2*d)
        pool = [x for x in range(m+1) if x not in [c, c+2*d]]
        hits = [c] + rng.sample(pool, rng.randrange(d)) + [c+2*d]
        lengths = [1] * (len(hits)-1)
        for _ in range(d-len(lengths)):
            lengths[rng.randrange(len(lengths))] += 1
        for i, j, r in zip(hits, hits[1:], lengths):
            if abs(j-i) > r:
                assert abs(i-c) <= d
                break
        else:
            raise AssertionError
        routes += 1

reversals = 0
for d in range(1,8):
    m = 400*d
    for _ in range(120):
        a = rng.randrange(5*d)
        b = rng.randrange(16*d, 20*d)
        c, f = sorted(rng.sample(range(200*d, 220*d), 2))
        r, s = rng.randint(1,d), rng.randint(1,d)
        path = list(range(a+1)) + [("r", i) for i in range(1,r)]
        path += list(range(c,b-1,-1)) + [("s", i) for i in range(1,s)]
        path += list(range(f,m+1))
        assert len(set(path)) == len(path)
        assert 0 < m-len(path)+1 == b-a+f-c-r-s < 100*d
        reversals += 1

prices = 0
for power in [32, 64, 128, 256]:
    for u,v in combinations(range(1,power//2+1),2):
        m = rng.randint(power-u+1, 2*power)
        G = m-(power-v)+1
        assert v-u < G <= m
        assert m-G+1 == power-v
        prices += 1

print("first shortening portions", routes)
print("simple reversed passages", reversals)
print("closed missed price windows", prices)
