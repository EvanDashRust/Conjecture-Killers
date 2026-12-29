"""Finite checks for the four short jump geometry and the exact hub qualification."""

from itertools import combinations, permutations, product


def walk(order, reversed_at=(True, True)):
    names = [(name, side) for name in order for side in (0, 1)]
    segments = [(names[i], names[i + 1]) for i in (1, 3, 5)]
    jumps = [
        ((left, side), (right, side ^ flip))
        for left, right, flip in zip("XY", "AB", reversed_at)
        for side in (0, 1)
    ]
    edges = segments + jumps
    path = [names[0]]
    while True:
        choices = [
            v
            for a, b in edges
            for u, v in ((a, b), (b, a))
            if u == path[-1] and v not in path
        ]
        if not choices:
            break
        assert len(choices) == 1
        path.append(choices[0])
    return [a + str(b + 1) for a, b in path]


def orders():
    total = 0
    for order in permutations("XYAB"):
        if order.index("Y") != order.index("X") + 1:
            continue
        lift = [(order.index(z) - order.index("Y")) % 4 for z in "AB"]
        p = walk(order)
        assert (len(p) == 8) == (lift[0] < lift[1])
        if len(p) == 8:
            print("".join(order), " ".join(p))
        total += 1
    print("Distinct pair orders", total)


def score():
    tested = 0
    for loss in product(range(4), repeat=4):
        for x, y in product(range(7, 11), repeat=2):
            for a, b in product(range(1, 11), repeat=2):
                value = x + y + a + b - sum(loss)
                assert 0 < value < 100
                tested += 1
    print("Shortening amounts", tested)


def bins():
    count = 0
    for k in range(4, 65):
        for i in range(k - 1):
            for a, b in combinations([j for j in range(k) if j != i and j != i + 1], 2):
                for target, other in ((a, b), (b, a)):
                    u = target + k * (target < i)
                    v = other + k * (other < i + 1)
                    order = (
                        "ABXY"
                        if target < i and other < i and target < other
                        else "XYAB"
                        if target > i + 1 and other > i + 1 and target < other
                        else "BXYA"
                        if target > i + 1 and other < i
                        else ""
                    )
                    assert (u < v) == bool(order)
                    count += 1
    for k in range(100, 500001):
        # Multiply the length inequality by 10000 k^2 (k+1).
        assert (5000 - 20) * k > 1001 * (k + 1)
    print("Consecutive-bin comparisons", count)


if __name__ == "__main__":
    orders()
    score()
    bins()
