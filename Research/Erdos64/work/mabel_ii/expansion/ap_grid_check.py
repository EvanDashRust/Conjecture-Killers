"""Integer and genuine-path checks for ap_grid and ap_close."""
from collections import Counter
from math import gcd
from random import Random
from itertools import product

stats = Counter()
rng = Random(640109)


def packets():
    for _ in range(350):
        M, R = rng.randrange(1, 9), rng.randrange(10, 125)
        J = R.bit_length() + 2
        pool = [rng.randint(1, R//2)*2 for _ in range(2*M*J*J)]
        pool += [1]*rng.randrange(M)
        rng.shuffle(pool)
        stage = 1
        while True:
            target = gcd(*pool)
            keep = []
            for _ in range(M):
                if not pool or gcd(*pool) != target:
                    break
                bucket = [pool.pop()]
                while gcd(*bucket) != target:
                    ix = next(i for i, t in enumerate(pool) if gcd(*bucket, t) < gcd(*bucket))
                    bucket.append(pool.pop(ix))
                assert len(bucket) <= J
                keep.append(bucket)
            if len(keep) == M:
                break
            assert pool and gcd(*pool) % target == 0 and gcd(*pool) >= 2*target
            stage += 1
            assert stage <= J
            stats["strict packet gcd increases"] += 1
        assert len(keep) == M and {gcd(*b) for b in keep} == {target}
        stats["common packet divisors"] += 1


def reserves():
    for d0 in range(1, 48):
        for _ in range(80):
            nums = [rng.randrange(1, 3*d0+1) for _ in range(20)]
            T = {0: 0}
            while any((x+a) % d0 not in T for a in nums for x in T):
                i = next(i for i, a in enumerate(nums) if
                         any((x+a) % d0 not in T for x in T))
                a = nums.pop(i)
                T.update({(x+a) % d0: y+a for x, y in T.items()})
                if nums and rng.randrange(2):
                    nums.pop(rng.randrange(len(nums)))
                assert len(T) <= d0
            d = gcd(d0, *nums)
            assert set(range(0, d0, d)).issubset(T)
            assert all(y % d0 == x and 0 <= y <= 3*d0*(d0-1) for x, y in T.items())
            W = 24*d0*d0
            for j in (2*W//5, W//2, 3*W//5-d):
                a = j + (-j % d)
                r = T[a % d0]
                assert (a-r) % d0 == 0 and W//4 <= a-r <= 3*W//4
                stats["whole-grid corrections"] += 1


def joins():
    for a, b in product(range(1, 21), repeat=2):
        for _ in range(9):
            lo, start = a*rng.randint(2, 7), b*rng.randint(1, 6)
            hi, stop = lo + a*(b+rng.randrange(20)), start + b*(a+rng.randrange(20))
            got = {u+v for u in range(lo, hi+1, a) for v in range(start, stop+1, b)}
            g = gcd(a, b)
            for t in range(lo+start+a*b, hi+stop-a*b+1, g):
                assert t in got
                stats["different step joins"] += 1
    for k in (10, 12, 15, 20, 25):
        K = 128*k
        for _ in range(100):
            cells = [rng.randint(1, 1 << k) for _ in range(K)]
            for j in rng.sample(range(K), K//50):
                cells[j] = 0
            left = next(i for i, t in enumerate(cells) if t)
            d = G = 0
            for i in range(left+1, K):
                if not cells[i]:
                    continue
                if i >= 9*K//10 and cells[i] % d == 0:
                    break
                G += 1
                d = gcd(d, cells[i])
            else:
                raise AssertionError("missing end")
            assert G*100 >= 84*K and cells[i] % d == 0
            assert 100*(i-left-1) >= 85*K
            assert 85*G > 71*K
            stats["late nondropping gcd"] += 1


def physical():
    # Each turn crosses its actual row, then comes back on the third.
    for d in range(1, 9):
        x, z = [1], [800]
        for i in range(1, 3*(d+1)):
            x.append(x[-1]+(1 if i % 3 == 1 else rng.randrange(1, 4)))
            z.append(z[-1]-(1 if i % 3 == 1 else rng.randrange(1, 4)))
        legs = {}
        for i, (a, b) in enumerate(zip(x, z)):
            cost = 2*d + ((b-a) % d)
            legs[i] = [a] + [(i, k) for k in range(cost-1)] + [b]
        lengths = set()
        for choices in product(range(2), repeat=d):
            for e in (3*d, 3*d+1):
                j = 0
                p = []
                for t, pick in enumerate(choices):
                    i, k = 3*t+pick, 3*t+2
                    p += list(range(j, x[i])) + legs[i]
                    p += list(range(z[i]-1, z[k], -1)) + legs[k][::-1]
                    j = x[k]+1
                p += list(range(j, x[e]+1))
                # The last power can see the partner, which must be unused.
                p += [("arm", e), z[e], ("exit", e), "Z"]
                assert len(p) == len(set(p))
                lengths.add(len(p)-1)
                stats["physical end approaches"] += 1
        for a in range(d):
            assert {v % gcd(a, d) for v in lengths} == set(range(gcd(a, d)))
            stats["terminal residue classes"] += 1


if __name__ == "__main__":
    packets()
    reserves()
    joins()
    physical()
    for name, count in sorted(stats.items()):
        print(name, count)
