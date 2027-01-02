"""Run python -B shared_linear_cycle_check.py. Uses only the standard library."""
from random import Random
from collections import Counter
from fractions import Fraction

rng = Random(7300111)


class Body:
    def __init__(self, remaining):
        self.plain = remaining > 0 and rng.random() < .65
        arity = 1 if self.plain else rng.randint(1, 5)
        self.kids = [Body(remaining-1) for _ in range(arity)] if remaining > 0 else []
        self.cost = 2 if self.plain else rng.randint(1, 8)
        self.length = self.cost + sum(c.length for c in self.kids)


def test_tree(root, ratio):
    cap = max(1, root.length//ratio)
    active = [(root, 0, False)]
    sums, counts = Counter(), Counter()
    runs = 0
    pay = total = last = 0
    while active:
        node, steps, continuing = active.pop()
        if node.length <= cap:
            total += node.length
            last += int(continuing)
            continue
        if node.plain:
            if not continuing:
                runs += 1
        else:
            sums[steps] += node.length
            counts[steps] += 1
            steps += 1
        pay += node.cost
        active.extend((c, steps, node.plain) for c in node.kids)
    assert all(x <= root.length for x in sums.values())
    assert all(x < ratio for x in counts.values())
    assert runs <= sum(counts.values()) + last
    assert total+pay == root.length
    return runs, sum(counts.values())


def frontier():
    totals = [0, 0]
    for _ in range(120):
        root = Body(12)
        for ratio in (5, 12, 21, 39):
            if root.length < 10*ratio:
                continue
            x, y = test_tree(root, ratio)
            totals[0] += x
            totals[1] += y
    return tuple(totals)


def budgets():
    checks = 0
    for p in (10**6, 10**9, 10**14):
        for rel in (10**3, 10**4, 10**5):
            for factor in (1, 2, 5, 8):
                # Lowest excess p/(2*factor), largest width through p/rel.
                floor = p//50
                diameter = p-floor
                K = p//(2*factor)
                loss = Fraction(12*(p//rel)*diameter, K)
                assert floor+loss < p//4
                assert floor+diameter-loss > p//2
                target = 1 << (p//4).bit_length()
                assert floor+loss < target < floor+diameter-loss
                checks += 1
    return checks


if __name__ == "__main__":
    print("Large plain runs and nonplain nodes", frontier())
    print("Uneven interpolation margins", budgets())
