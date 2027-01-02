"""Run python -B shared_body_width_check.py. No dependencies."""

from fractions import Fraction
from math import log2
from random import Random

rng = Random(764103)


def tree():
    count = runs = 0
    for _ in range(100):
        root = rng.randrange(100, 2000)
        weights = [root]
        current = [(root, 0)]
        spent = 0
        while current:
            w, depth = current.pop()
            if w < 2 or depth >= 15:
                spent += w
                continue
            cuts = sorted(rng.sample(range(w+1), min(w, rng.randint(1, 6))))
            kids = [b-a for a, b in zip([0]+cuts, cuts+[w]) if a != b]
            kids.sort(reverse=True)
            spend = rng.randint(0, kids[-1])
            kids[-1] -= spend
            kids = [x for x in kids if x]
            spent += w-(kids[0] if kids else 0)
            weights.extend(kids[1:])
            current.extend((v, depth+1) for v in kids)
            count += 1
        assert spent == sum(weights)
        assert sum(weights) <= root*(1+log2(root))
        runs += len(weights)
    return count, runs


def gaps():
    gaps = steps = 0
    for _ in range(100):
        R = rng.randint(1, 20)
        cost, count, total = 0, 0, 0
        prev, paid = None, []
        for _ in range(700):
            if rng.randrange(3) == 0:
                increment = rng.choice([1, 2])
                smaller = rng.choice([1, 2, 3, 4, 100, 500])
                total += smaller
                cost += smaller
                count += 1
                was_direct = False
                continue
            steps += 1
            direct = not (prev is None or was_direct) and rng.randrange(2)
            was_direct = direct
            if not direct:
                d = rng.randint(1, R)
                if prev is not None and prev[0] >= 4*R+20:
                    t, last, base, S = prev
                    if cost-last <= t/2:
                        assert abs(cost+d-base) <= t+1
                    else:
                        assert cost-last <= 4+3*(total-S)
                        assert total-S >= t/10
                        assert not paid or t > paid[-1]
                        paid.append(t)
                        gaps += 1
                prev = count, cost, cost+d, total
            cost += 2
        assert len(paid)*(len(paid)-1) <= 20*total
    # One unit at the closure fills all the intermediate binary steps.
    for k in range(1, 50):
        sums = {0, 1}
        for _ in range(k):
            d = rng.randint(1, 2)
            sums |= {x+d for x in sums}
        assert set(range(k+2)) <= sums
    return steps, gaps


def ratios():
    checked = 0
    for _ in range(3000):
        lengths = [rng.randint(1, 5000) for _ in range(rng.randint(1, 80))]
        widths = [rng.randint(1, l) for l in lengths]
        top = sum(widths)+rng.randint(0, 1000)
        left = max(Fraction(a, b) for a, b in zip(lengths, widths))
        assert left >= Fraction(sum(lengths), top)
        checked += 1
    return checked


if __name__ == "__main__":
    print("Selected tree nodes and chains", tree())
    print("Plain steps and paid gaps", gaps())
    print("Child ratio selections", ratios())
