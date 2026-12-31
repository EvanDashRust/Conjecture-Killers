"""Check the divisor selection and realized subset sums in small samples."""
from collections import Counter
from math import gcd
from random import Random

rng = Random(641043)
stats = Counter()


def trial(L):
    choices = []
    step = rng.randint(1, 4)
    for _ in range(100):
        increments = rng.sample(range(step, L + 1, step), L // (step * 2))
        sizes = [sum(x % d == 0 for x in increments) for d in range(1, L + 1)]
        d = max(range(1, L + 1), key=lambda g: sizes[g - 1] ** 2 * g)
        E = [x // d for x in increments if x % d == 0]
        assert d * len(E)**2 >= len(increments)**2
        assert gcd(*E) == 1 and d <= (L / len(increments))**2
        for q in range(2, L // d + 1):
            assert q * sum(x % q == 0 for x in E)**2 <= len(E)**2
        choices.append((d, E))
        stats["divisor tests"] += 1

    d = Counter(d for d, E in choices).most_common(1)[0][0]
    sets = [E for q, E in choices if q == d]
    for t in range(30):
        picked = [rng.choice(E) for E in sets]
        mask = 1
        for x in picked:
            mask |= mask << x
        U = sum(picked)
        a, b = (U + 2) // 3, 2 * U // 3
        values = ((1 << (b - a + 1)) - 1) << a
        if mask & values == values:
            stats["central blocks"] += 1
            stats["nonunit grids"] += int(d > 1)
            break
    else:
        raise AssertionError("Finite trial found no good increments")


for L in (32, 64, 96, 128):
    for _ in range(25):
        trial(L)
for key in sorted(stats):
    print(key, stats[key])
