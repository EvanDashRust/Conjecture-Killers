"""Finite checks for the ladder cap and bridge arguments."""
from itertools import product, permutations
from random import Random


def path(n, a, b):
    points = [(0, a)]
    keep = n - 2
    if (keep + a - b) % 2:
        keep -= 1
    for j in range(1, n):
        points.append((j, a))
        if j <= keep:
            a ^= 1
            points.append((j, a))
    assert len(set(points)) == len(points) and a == b
    assert points[0][0] == 0 and points[-1][0] == n - 1
    assert all(0 < j < n - 1 for j, _ in points[1:-1])
    assert keep >= n - 3


def nonbridge(E, i):
    a, b = E[i]
    seen = {a}
    while True:
        old = len(seen)
        for j,(x,y) in enumerate(E):
            if j != i and (x in seen or y in seen):
                seen.update([x,y])
        if old == len(seen):
            return b in seen


def test(q, order, flips):
    # Each ladder i has two disjoint rails. Split each in two subladders.
    names = [(4*i,4*i+1) for i in range(q)] + [(4*i+2,4*i+3) for i in range(q)]
    paths = []
    k = 4*q
    for j in order:
        seq = [4*(j//2), 4*(j//2)+1, k, 4*(j//2)+2, 4*(j//2)+3]
        k += 1
        if flips[j]:
            seq = seq[::-1]
        paths.append(seq)
    E = names.copy()
    for j,(a,b,c,d,e) in enumerate(paths):
        E.extend([(b,c), (c,d), (e,k), (k,paths[(j+1)%len(paths)][0])])
        k += 1
    for j,seq in enumerate(paths):
        i = order[j] // 2
        for t in range(4*q, 8*q):
            if t < 6*q and order[t-4*q]//2 == i:
                continue
            H = E + [(seq[2], t)]
            assert nonbridge(H, i) or nonbridge(H, i+q)


def cap_restore(rng, q):
    nodes = 2*q
    marked = [(2*i,2*i+1) for i in range(q)]
    ex = [(rng.randrange(nodes),rng.randrange(nodes)) for _ in range(2*q+1)]
    E = marked + ex
    F = [(2*x + rng.randrange(2), 2*y + rng.randrange(2)) for x,y in E]
    F += [(2*i,2*i+1) for i in range(nodes)]
    for i in range(q):
        assert nonbridge(E, i) == nonbridge(F, i)


if __name__ == "__main__":
    assert __debug__
    for n in range(5,500):
        for a,b in product(range(2), repeat=2):
            path(n,a,b)
    print("zigzag end choices through", n)
    rng = Random(69275894)
    count = 0
    for q in [1,2,3]:
        for order in permutations(range(2*q)):
            if order[0] != 0:
                continue
            for flips in product([False, True], repeat=q):
                signs = [b for f in flips for b in [False, f]]
                test(q,order,signs)
                count += 1
    print("central departure systems", count)
    for _ in range(2000):
        cap_restore(rng,rng.randrange(1,8))
    print("random cap expansions", 2000)
