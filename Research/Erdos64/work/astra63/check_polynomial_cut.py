"""Small independent tests of the arithmetic in polynomial_cut.md."""
from collections import deque
from itertools import combinations, product
from math import gcd
from random import Random

rng = Random(640512)


def realize(available, p):
    # Find a short signed representation, without an extended Euclidean step.
    a, b = gcd(*available), max(available)
    ways = {0: ()}
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for d in available:
            j = (i + d) % b
            if j not in ways:
                ways[j] = ways[i] + (d,)
                queue.append(j)
    w = ways[a % b]
    assert len(w) <= b - 1
    j, r = divmod(sum(w) - a, b)
    assert r == 0 and -1 <= j <= p
    terms = w + (-b if j >= 0 else b,) * abs(j)
    assert sum(terms) == a and len(terms) <= 2*p
    return terms


def diff_test():
    n = 0
    for p in range(1, 12):
        for j in range(1, p+1):
            for ds in combinations(range(1, p+1), j):
                for b in ds:
                    # Exercise all starting moduli.
                    a = gcd(*ds)
                    residues = {0}
                    for _ in range(b-1):
                        residues |= {(r+d) % b for d in ds for r in residues}
                    assert a % b in residues
                realize(ds, p)
                n += 1
    print("difference subsets", n)
    tests = 0
    destroyed = 0
    for _ in range(600):
        p = rng.randrange(6, 33)
        a = rng.randint(1, p//2)
        links = []
        for _ in range(rng.randint(5*p, 11*p)):
            subset = rng.sample(range(1, p//a+1), rng.randint(2, p//a))
            links.append(sorted(set([0]+[d*a for d in subset])))
        for k in range(p):
            links[k] = sorted(set([0, 1, a, p]))
        dif = [{j-i for i, j in combinations(es, 2)} for es in links]
        freq = {d for d in range(1, p+1) if sum(d in v for v in dif) >= 4*p}
        good = {i for i, v in enumerate(dif) if v <= freq}
        assert len(dif)-len(good) < 4*p*p
        available = set().union(*(dif[i] for i in good))
        if not available:
            continue
        used = set()
        totals = [0, 0]
        for d in realize(available, p):
            ix = next(i for i, v in enumerate(dif) if i not in used and abs(d) in v)
            used.add(ix)
            destroyed += int(ix not in good)
            u, v = next((i, j) for i in links[ix] for j in links[ix] if j-i == d)
            totals[0] += u
            totals[1] += v
        assert totals[1] - totals[0] == gcd(*available)
        tests += 1
    print("menu systems", tests, "uses of disregarded links", destroyed)
    assert destroyed > 0


def packet_test():
    spans = 0
    for n in range(4, 15):
        for bits in product((0, 1), repeat=(n+1)//2):
            survivors = [2*i for i, flag in enumerate(bits) if flag]
            arms = survivors[::2]
            switches = survivors[1::2]
            for i, j in combinations(range(len(arms)), 2):
                x, y = arms[i], arms[j]
                changes = [s for s in switches if x < s < y]
                assert len(changes) >= j-i
                assert all(k not in survivors for k in range(x+1, y, 2))
                spans += 1
    print("intervening spans", spans)


def signed_test():
    for _ in range(500):
        p = rng.randint(3, 24)
        r = rng.randint(1, 60)
        links = []
        for _ in range(r):
            a = rng.randrange(1, p)
            links.append({a, a+1, rng.randint(1, p)})
        lo = sum(min(e) for e in links)
        hi = sum(max(e) for e in links)
        mask = 1
        for e in links:
            old = mask
            mask = 0
            for d in e:
                mask |= old << d
        for t in range(lo+p*p, hi-p*p+1):
            assert (mask >> t) & 1
        assert any(mask >> k & 1 for k in range(lo, min(lo+p*p, hi)+1))
    print("interval systems", 500)


def entropy_test():
    n = 0
    for B in [1, 2, 3, 7, 8, 15, 16, 1025, 2**20, 10**9]:
        for inv in [1, 2, 5, 37, 2**19]:
            b = (1024*B*inv-1).bit_length()
            for C in [1, 36, 10**5]:
                U = B*C
                D = 1 << (16384*(U+B)*B*inv-1).bit_length()
                S = D >> b
                assert S >= 1 << (B.bit_length()-1)
                d = ((D-U)//S-1)*S
                assert d > 0 and d-S >= D//4
                assert d+S <= D-U and d-S >= D-U-3*S
                assert (2*U + 3*S)*1024*B*inv <= 5*D
                n += 1
    print("child and shortfall inequalities", n)
    count = 0
    for a in range(1, 200):
        two_part = a & -a
        for j in range(32):
            c = 2 << j
            if c % two_part == 0:
                assert c % a in {pow(2, t, a) for t in range(64, 64+199)}
                count += 1
    print("recurrent classes with multiplicities", count)


if __name__ == "__main__":
    diff_test()
    packet_test()
    signed_test()
    entropy_test()
