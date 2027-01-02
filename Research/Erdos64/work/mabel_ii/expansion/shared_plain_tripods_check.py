"""Run python -B shared_plain_tripods_check.py. No dependencies."""

from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random

rng = Random(728876)


def assignments():
    count = 0
    for _ in range(100):
        labels = range(5)
        lists = [rng.sample(range(6), rng.randrange(1, 4)) for _ in labels]
        records = [(i, a, b) for a in labels for b in labels if a <= b
                    for i in lists[a] if i in lists[b]]
        best = max(sum(choice[a] == choice[b] == i for i, a, b in records)
                   for choice in product(*lists))
        mean = sum((Fraction(1, len(lists[a])*(len(lists[b]) if a != b else 1))
                    for i, a, b in records), start=Fraction(0))
        assert best >= mean >= Fraction(len(records), 9)
        count += len(records)
    return count


def five():
    count = 0
    for p in permutations(range(5)):
        idx = next((i, j, k) for i, j, k in combinations(range(5), 3)
                   if p[i] < p[j] < p[k] or p[i] > p[j] > p[k])
        for prices in product((1, 8, 25), repeat=5):
            def delta(i, j):
                return prices[i]+prices[j]+abs(p[i]-p[j])-(j-i)
            i, j, k = idx
            assert delta(i, j)+delta(j, k)-delta(i, k) == 2*prices[j]
            count += 1
    return count


def margins():
    assert 101000-60001 > 0
    assert 3*20000+1 == 60001
    assert 2*1001 < 2003
    assert 4999 > 2005
    assert 2005+5000 < 8000
    assert 101000-5000-2-8000 == 87998 > 20000
    return 6


if __name__ == "__main__":
    print("Possible double-label records", assignments())
    print("Variable middle identities", five())
    print("Assignment and price margins", margins())
