"""Small geometry controls for fixed_fraction_parity, Sections 2 to 4.

All costs are positive integers. The synthetic graphs here do not have to
satisfy the global dyadic or minimum-order hypotheses.
"""
from itertools import combinations
from random import Random

rng = Random(640320)


def transit_extrema(G, start, end):
    lo, hi = 10**20, 0
    todo = [(start, 1 << start, 0)]
    while todo:
        u, live, w = todo.pop()
        if u == end:
            lo, hi = min(lo, w), max(hi, w)
        else:
            for v, k in G[u]:
                if not (live >> v & 1):
                    todo.append((v, live | 1 << v, w+k))
    return lo, hi


def test_trim(n):
    touched_left = touched_inside = no_loss = 0
    for _ in range(n):
        # 0 is x, 1 is u. Internal coordinates in R are physical.
        k = rng.randint(2, 7)
        pts = [rng.randrange(1, 8) for _ in range(k+1)]
        costs = [sum(pts[:j]) for j in range(k+2)]
        t = costs[-1]
        T = rng.randint(5, 5*k+6)
        left = list(range(-2, 0))
        inner = sorted(rng.sample(range(1, T), min(T-1, rng.randint(1, 4))))
        coord = left + [0] + inner + [T]
        G = [[] for i in range(2+k+len(left+inner))]

        def add(u, v, w):
            G[u].append((v, w))
            G[v].append((u, w))

        line = list(range(k+2, k+2+len(left))) + [0]
        line += list(range(k+2+len(left), len(G))) + [1]
        for i in range(1, len(line)):
            add(line[i-1], line[i], coord[i]-coord[i-1])
        R = [0]+list(range(2, k+2))+[1]
        for a, b, c in zip(R, R[1:], pts):
            add(a, b, c)
        early, inside = set(), set()
        for j, v in enumerate(line):
            if v in (0, 1):
                continue
            at = rng.sample(range(1, k+1), rng.randint(1, min(k, 2)))
            for i in at:
                add(v, R[i], rng.randint(1, 10))
                (early if coord[j] < 0 else inside).add(costs[i])
        lo, hi = transit_extrema(G, line[0], line[-1])
        s = hi-lo
        assert abs(T-t) <= s
        assert 2*max(early, default=0) <= 3*s
        assert len(inside) <= 3*(2*(T+s)-T-t) <= 9*s
        assert len(early | inside) <= 11*s+1
        touched_left += len(early)
        touched_inside += len(inside)
        no_loss += not (early | inside)
    print("weighted hulls", n, "left sites", touched_left,
          "interior sites", touched_inside, "no loss", no_loss)


def test_guards(n):
    for _ in range(n):
        C = rng.randint(1, 16)
        b = rng.randint(3, 300)
        X = sorted(rng.sample(range(1, 5*b), rng.randint(3, min(12, 5*b-1))))
        classes = {}
        for v in X:
            classes.setdefault(min(v,b).bit_length(), []).append(v)
        for vals in classes.values():
            if len(vals) < 3:
                continue
            trio = vals[-3:]
            w = {t:rng.randint(1, b) for t in trio}
            changed = [(y,z) for y,z in combinations(trio, 2) if w[y]+w[z] != z-y]
            assert changed
            y, z = rng.choice(changed)
            assert min(C*z, b) <= 2*C*y
            assert sum(v > z for v in vals) <= 1
    print("dyadic contact families", n)


test_trim(2500)
test_guards(12000)
