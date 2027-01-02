"""Finite checks for the fair decision count, reflected grid and renewal."""
from collections import Counter
from fractions import Fraction
from random import Random


def decisions(rng, prices, b, depth):
    """Exactly average every survivor charge. An unforced choice may lose prices."""
    if not depth or not prices:
        return sum(b[z] for z in prices), sum(1 << b[z] for z in prices)
    if rng.randrange(5) == 0:
        keep = [z for z in prices if rng.randrange(10)]
        return decisions(rng, keep, b, depth - 1)
    choices = {z: rng.choice([1, 2, 3, 3, 3, 3, 3]) for z in prices}
    bills = []
    for side in (1, 2):
        keep = [z for z in prices if choices[z] & side]
        update = {z: b[z] + (choices[z] != 3) for z in keep}
        bills.append(decisions(rng, keep, update, depth - 1))
    return tuple(Fraction(x + y, 2) for x, y in zip(*bills))


def reflected(p, R, a, breaks, cnt):
    D = 1 << (p.bit_length()-1)
    f = 0
    stops = []
    while 16*f < 15*p:
        j = breaks.get(f, 2)
        if j != 2:
            stops.append((f, f+j))
        f += j
    assert 0 < a <= a+R <= p-f
    lost = 0
    for x in range(1, p-f+1):
        i = (D-x-a-R+1)//2
        j = (D-x-a)//2
        assert p < 6*i and 5*j < 3*p and j-i+1 >= R//2-1
        if any(f-v <= j and f-u >= i for u,v in stops):
            lost += 1
            continue
        rem = sum(v-u for u,v in stops if v < f-j)
        start = i + ((f-rem-i) & 1)
        count = (j-start)//2+1
        for t in [start, start+2*(count-1)]:
            assert (f-t-rem) % 2 == 0
            assert a <= D-x-2*t <= a+R
        assert 4*count >= R-12
        assert 100*(count-8*8-6) >= 14*R
        cnt["clean"] += 1
    assert lost <= sum(2*(v-u)+R+1 for u,v in stops)
    cnt["lost"] += lost


def renewal(rng, cnt):
    for _ in range(100000):
        p = rng.randrange(10**9, 10**12)
        j = (rng.randrange(10**8, p+1) if rng.randrange(2) else
             rng.randrange(p+1, p+p//10000+1))
        w = rng.randrange(1, 100000)
        d, c = rng.randrange(1, p//80000), rng.randrange(1, p//80000)
        l = rng.randrange(1, 4999*j//5000-w+1)
        u = l+w
        T = 1 << (d+l+c-1).bit_length()
        if T <= d+u+c:
            cnt["already forbidden"] += 1
            continue
        a, b = T-u-c-1, T-l-c+1
        assert d <= a < b <= p and b-a == w+2
        assert a+1+u+c == T == b-1+l+c
        assert (10000 if j <= p else 20000)*(p-b) >= p
        cnt["renewed" if j <= p else "reverse"] += 1


if __name__ == "__main__":
    rng = Random(640868)
    cnt = Counter()
    for n in range(1, 101):
        for trial in range(5):
            cost, moment = decisions(rng, range(n), Counter(), 8)
            assert 2*cost <= moment <= n
            cnt["adaptive trees"] += 1
    for p in (2**19-1, 2**19, 2**19+1):
        for a in (27, 12971):
            for r in (9000, 9001):
                reflected(p, r, a, {243520: 5, 300001: 3, 369520: 7}, cnt)
    assert cnt["lost"] and cnt["clean"]
    renewal(rng, cnt)
    print("Nested menus at depth 8, exact mean. Reflections across a power. Integer bank screens.")
    print(sorted(cnt.items()))
