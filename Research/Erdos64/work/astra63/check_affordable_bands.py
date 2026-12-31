"""Finite controls for affordable_bands. All prices are edge counts."""
from random import Random
from itertools import combinations, product
from math import ceil


def erase(seq):
    out = []
    for v in seq:
        if v in out:
            out = out[:out.index(v)+1]
        else:
            out.append(v)
    return out


def approaches(rng):
    overlaps = 0
    for i in range(5000):
        n = rng.randrange(6, 30)
        a, b = 0, n
        inside = list(range(1, n))
        to_left = rng.sample(inside, rng.randrange(1, n))
        to_right = rng.sample(inside, rng.randrange(1, n))
        u, v = to_left[-1], to_right[-1]
        middle = list(range(u, v + 1)) if u <= v else list(range(u, v-1, -1))
        seq = [a] + to_left[:-1] + middle + to_right[::-1][1:] + [b]
        out = erase(seq)
        assert out[0] == a and out[-1] == b and len(out) == len(set(out))
        available = {frozenset(e) for e in zip(seq, seq[1:])}
        assert all(frozenset(e) in available for e in zip(out, out[1:]))
        assert len(out) <= len(seq)
        overlaps += len(out) < len(seq)
    print("approach joins 5000, requiring loop erasure", overlaps)


def test_layout(rng, exchange):
    # Oriented through rails with a bypass from P0 to Pn or Qn.
    # P0,Q0 are left, Pn,Qn right. All intermediate rungs have
    # private paths. A subset can be made unavailable.
    n = rng.randrange(21, 32)
    P = [('P', i) for i in range(n+1)]
    Q = [('Q', i) for i in range(n+1)]
    w = {}
    def put(a, b, t):
        w[frozenset([a,b])] = t
    for rail in (P, Q):
        for a, b in zip(rail, rail[1:]):
            put(a, b, rng.randrange(1, 9))
    for i in range(1, n):
        put(P[i], Q[i], rng.randrange(1, 10))
    put(P[0], Q[n] if exchange else P[n], rng.randrange(1, 30))
    def price(route):
        return sum(w[frozenset(e)] for e in zip(route, route[1:]))
    allowed = sorted(rng.sample(range(1, n), rng.randrange(ceil((n-1)/2), n)))
    stop = allowed.pop() if exchange else n
    choices = []
    for j in range(0, len(allowed)-2, 3):
        triple = allowed[j:j+3]
        for a, b in combinations(triple, 2):
            detour = [Q[a]] + P[a:b+1] + [Q[b]]
            if price(detour) != price(Q[a:b+1]):
                choices.append((a,b,detour))
                break
        else:
            raise AssertionError("no change")
    first = [P[0], Q[n] if exchange else P[n]]
    totals = set()
    for selected in product((0, 1), repeat=len(choices)):
        second = []
        k = 0
        for (a,b,detour), keep in zip(choices, selected):
            if keep:
                second += Q[k:a]+detour
                k = b+1
        second += Q[k:stop+1]
        if exchange:
            second += P[stop:]
        both = first + second
        assert first[0] == P[0] and second[0] == Q[0]
        assert {first[-1],second[-1]} == {Q[n],P[n]}
        assert len(both) == len(set(both))
        totals.add(price(first) + price(second))
    assert len(totals) >= len(choices)+1
    return (1 << len(choices)), len(choices)


def triple_test(rng):
    for _ in range(10000):
        feet = rng.sample(range(100),3)
        gaps = [rng.randrange(1,12) for _ in range(2)]
        stem = [rng.randrange(1,12) for _ in range(3)]
        def dist(i,j):
            return stem[i]+stem[j]+sum(gaps[min(i,j):max(i,j)])
        a,b,c = sorted(range(3), key=feet.__getitem__)
        assert dist(a,b)+dist(b,c) >= dist(a,c)+2
        assert any(dist(i,j)!=abs(feet[i]-feet[j]) for i,j in combinations(range(3),2))
    print("interference triples", 10000)


if __name__ == '__main__':
    rng = Random(62631)
    approaches(rng)
    triple_test(rng)
    for ex in (0,1):
        rows = [test_layout(rng, ex) for _ in range(250)]
        print("pairing exchanged", bool(ex), "realizations", sum(row[0] for row in rows),
              "independent nonzero choices", sum(row[1] for row in rows))
