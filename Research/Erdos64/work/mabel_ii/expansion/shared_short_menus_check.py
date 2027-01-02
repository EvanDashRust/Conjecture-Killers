"""Arithmetic controls for shared_short_menus.md."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random

rng = Random(7103)
counts = Counter()


def diff_gcd(prices):
    return gcd(*(p-min(prices) for p in prices))


for i,j,k,l in combinations(range(14),4):
    for a,b in product(range(1,10),repeat=2):
        assert (k-i-a)+(l-j-b)-(j-i+l-k-a-b) == 2*(k-j)
        counts["reversal identities"] += 1

for _ in range(900):
    start,finish = sorted(rng.sample(range(17),2))
    A = {rng.randint(1,18) for _ in range(6)}
    B = {rng.randint(1,18) for _ in range(6)}
    if len(A) < 2:
        continue
    for length in (0,2,9,20):
        menu = {16} | {16-(finish-start)+a+b+length for a in A for b in B}
        d = diff_gcd(menu)
        assert d > 0 and diff_gcd(A)%d == 0 and diff_gcd(B)%d == 0
        assert any(a+min(B)+length != finish-start for a in A)
        counts["panel divisors"] += 1
    p = rng.randint(2,8)
    positions = rng.sample(range(5*p*p),p*p)
    values = [rng.randrange(1,p+1) for _ in positions]
    q, number = Counter(values).most_common(1)[0]
    kept = [x for x,d in zip(positions,values) if d == q]
    assert number >= p and len({x+q for x in kept}) == len({x-q for x in kept}) == number
    counts["injective classes"] += 1

assert 100000+1000-1201-2301 > 3000 and 1200+1004 < 2300
for name,value in sorted(counts.items()):
    print(name,value)
print("OK")
