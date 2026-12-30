"""Finite arithmetic and physical checks for online_polygons.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def add(S, h, q):
    h %= q
    return S | (((S << h) | (S >> (q-h))) & ((1 << q) - 1))


def boundary(c):
    for q in range(2, 10):
        for D in (4, 5, 8):
            pieces = list(combinations(range(D), (3*D+3)//4))
            for S in range(1, 1 << q):
                s = S.bit_count()
                gain = [(add(S, j, q).bit_count()-s) for j in range(q)]
                for a in pieces:
                    for start in range(q):
                        # Normalized small model. Average translation must give
                        # a constant fraction of average all-residue expansion.
                        total = sum(gain[(start+i) % q] for i in a)
                        steps = (q//2+D//4-1)//(D//4)
                        assert total * 8 * steps * q >= s*(q-s)*len(a)
                        c["translation tests"] += 1
                        odd = sum(gain[(2*(start+i)+1) % q] for i in a)
                        assert odd*(8*steps+1)*q >= s*(q-s)*len(a)
                        c["odd progression tests"] += 1


def masks(B):
    return {q: 1 for q in range(2,B+1)}


def choose(R, opts, n, B):
    # Minimize the exact total new potential.
    rationals = {}
    for h in opts:
        counts = Counter(add(s, h, q).bit_count() for q, s in R.items())
        rationals[h] = sum(Fraction(t, n) for n, t in counts.items())
    z = sum(Fraction(1, q) for q in R)
    v = sum(Fraction(1, s.bit_count()) for s in R.values())-z
    h = min(rationals, key=rationals.get)
    # Every list retains at least 3/4 of the allowed differences.
    assert (rationals[h]-z) * (400*B) <= (400*B-n)*v
    for q in R:
        R[q] = add(R[q], h, q)
    return h


def packet(seed, c):
    rng = Random(seed)
    B = 128
    scale = 1 + seed%2
    gains = []
    turns = []
    ends = []
    R = masks(B)
    chosen_class = []
    rest = []
    for i in range(168):
        n = rng.randrange(100, B+1)
        D = n//6
        remaining = rng.sample(range(1, D+1), (3*D+3)//4)
        if n%2 == 2-scale and len(ends) < 2:
            vals = {(n-2*d)//scale: d for d in remaining}
            h = choose(R, vals, n, B)
            d = vals[h]
            chosen_class.append((h, [i]))
            if all(s.bit_count() == q for q, s in R.items()):
                ends.append(len(chosen_class))
                R = masks(B)
                c["reserve at scale "+str(scale)] += 1
        else:
            d = remaining[0]
            rest.append(i)
        turns.append((n, d))
    assert len(ends) == 2
    gains.extend(chosen_class)
    pending = None
    for i in rest:
        n,d = turns[i]
        if n%scale and pending is None:
            pending = i
            continue
        ids = [i]
        step = n-2*d
        if n%scale:
            ids.append(pending)
            r,old = turns[pending]
            step += r-2*old
            pending = None
            c["original odd pairs"] += 1
        gains.append((step//scale, ids))
    chosen = {0: 0}
    for h, ids in gains:
        assert scale*h == sum(turns[i][0]-2*turns[i][1] for i in ids)
        change = sum(1 << i for i in ids)
        chosen.update({price+h: bits | change for price, bits in chosen.items()})
    loss = sum(h for h, ids in gains[:ends[-1]])
    W = sum(h for h, ids in gains)
    assert 2*loss+B < W
    assert all(h in chosen for h in range(loss, W-loss+1))
    c["covered central prices"] += W-2*loss+1
    # A closing odd circuit allows a parity correction at that corner.
    start = 1 + sum(d+1 for n, d in turns)
    d = 1 if start%2 else 100
    start += d
    assert start%2 == 0
    target = 1 << (start+scale*loss-1).bit_length()
    bits = chosen[(target-start)//scale]
    turns.append((101,d))
    physical = []
    edges = set()
    for i, (n, d) in enumerate(turns):
        for j in range(n):
            edges.add(frozenset([(i, j), (i, (j+1)%n)]))
        edges.add(frozenset([(i,d), ((i+1)%len(turns),0)]))
        if bits >> i & 1:
            sites = [0] + list(range(n-1,d-1,-1))
        else:
            sites = list(range(d+1))
        physical.extend((i,z) for z in sites)
    assert len(physical) == len(set(physical)) == target
    for u,v in zip(physical, physical[1:] + physical[:1]):
        assert frozenset((u,v)) in edges
    c["physical circuits"] += 1
    c["physical lengths checked"] += target


def closing(c):
    for n, t in product((2, 3, 4, 8, 10), range(1, 17)):
        for S in combinations(range(t), min(t, 2*n+2)):
            if len(S) <= 2*n+1:
                continue
            a, b = S[0], S[n+1]
            assert b-a > n and t-b > n
            c["return placements"] += 1
    for path, chord1, chord2 in product(range(4), range(2), range(2)):
        first = (path & 1) ^ (path >> 1) ^ chord1
        second = (path >> 1) ^ chord2
        third = (path & 1) ^ chord1 ^ chord2
        assert first ^ second ^ third == 0
        assert not all([first, second, third])
        c["parity triples"] += 1


if __name__ == "__main__":
    c = Counter()
    boundary(c)
    closing(c)
    for seed in range(12):
        packet(seed, c)
    for k, v in sorted(c.items()):
        print(k, v)
