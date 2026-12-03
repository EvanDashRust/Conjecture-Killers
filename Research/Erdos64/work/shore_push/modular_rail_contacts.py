"""Check the modular p=1024 two-link obstruction on every contact pair."""

from collections import Counter
from itertools import combinations

p = 1024
modulus = p + 2
slope = 379
f = [(slope * (i + 1) - 1) % modulus for i in range(p + 1)]
assert sorted(f) == list(range(p + 1))
assert all((i - value) % 2 == 0 for i, value in enumerate(f))
assert slope % 27 == 1 and slope % 19 == 18
assert all(pow(2, d, q) != 1 for q in (27, 19) for d in range(1, 18))
assert all(pow(2, 18, q) == 1 for q in (27, 19))

count = 0
divisors = Counter()
for i, j in combinations(range(p + 1), 2):
    distance = j - i + abs(f[j] - f[i])
    q = 19 if f[i] < f[j] else 27
    assert distance % q == 0
    for length in (distance + 2, 2 * p + 4 - distance):
        assert length & (length - 1)
    count += 1
    divisors[q] += 1
print("p =", p, "contact pairs =", count, "divisor counts =", dict(divisors))
