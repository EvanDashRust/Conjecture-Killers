"""Exact subset test on a specified incidence list; deterministic sampled hosts."""
from itertools import permutations, combinations_with_replacement
from random import Random
from collections import Counter


def nullbasis(rows, width):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    basis = []
    for free in sorted(set(range(width)) - pivots.keys()):
        v = 1 << free
        for i, row in sorted(pivots.items()):
            v |= ((row & v).bit_count() % 2) << i
        basis.append(v)
    assert all((row & v).bit_count() % 2 == 0 for row in rows for v in basis)
    return basis


def words(p):
    return {0} | {(1 << a) | (1 << b) for a, b in zip(p, p[1:] + p[:1])} | {
        sum(1 << j for j in p if j != i) for i in p}


def count_matchable(pents):
    masks = [sum(1 << i for i in p) for p in pents]
    basis = nullbasis(masks, max(masks).bit_length())
    menus = [words(p) for p in pents]
    answers = []
    v = 0
    for idx in range(1, 1 << len(basis)):
        v ^= basis[(idx & -idx).bit_length()-1]
        if all((v & m) in menu for m, menu in zip(masks, menus)):
            answers.append(v)
    return answers


def sample(rng, r):
    # Randomize a valid biregular incidence by 30r port switches.
    n = 5*r//3
    groups = [[(5*i + j) % n for j in range(5)] for i in range(r)]
    for _ in range(30*r):
        i,j = rng.sample(range(r),2)
        a,b = rng.randrange(5),rng.randrange(5)
        v,w = groups[i][a],groups[j][b]
        if w not in groups[i] and v not in groups[j]:
            groups[i][a],groups[j][b] = w,v
    for p in groups:
        rng.shuffle(p)
    assert sorted(Counter(i for p in groups for i in p).values()) == [3]*n
    return groups


if __name__ == '__main__':
    orders = [(0,) + p for p in permutations(range(1,5)) if p[0]<p[-1]]
    hist = Counter(len(count_matchable(pp)) for pp in combinations_with_replacement(orders,3))
    print('K_5,3', sum(hist.values()), 'cyclic-order multisets; solutions histogram', sorted(hist.items()))
    rng = Random(640515)
    for r, draws in [(6,1000),(9,1000),(12,400),(15,100),(18,30)]:
        low = None
        for _ in range(draws):
            p = sample(rng,r)
            a = count_matchable(p)
            if low is None or len(a) < low:
                low = len(a)
                worst = p
            if not a:
                print('zero donor',r,p)
                break
        print(r, 'polygons, at most', draws, 'draws, min nonempty solutions',low,
              'first minimum',worst if not low else '')
