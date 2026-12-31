"""Finite checks of the direct shared-tail turn and greedy multi-price covering."""
from random import Random
from itertools import product


def tail_test():
    n = 0
    for s, u, t, a, b, d in product(range(1,9), range(1,9), range(1,7),
                                     range(1,7), range(1,7), range(1,7)):
        if u > s or min(a, b, d) < t:
            continue
        # U goes directly from pivot to moving station, with price b there.
        # V uses the moving station at price d and then the common tail t.
        direct_u = a + b + (s-u)
        through_v = u + d + t
        assert direct_u-through_v == (a+t)+s-2*u-2*t+(b-d)
        n += 1
    return n


def trial(rng, n):
    labels = rng.randint(1, 10)
    data = [(i, rng.randrange(labels), 1 << rng.randrange(1,7)) for i in range(n)]
    # At class D, cells contain D vertices. Changing each individual maximum
    # to an arbitrary integer in its class may not increase it beyond 2D.
    groups = {}
    for i, y, d in data:
        groups.setdefault((d,y,i//d), []).append(i)
    records = set()
    pairs = []
    for (d,y,_), positions in groups.items():
        for a in positions:
            for b in positions:
                if a < b:
                    pairs.append((d,y,a,b))
                    records.update((a,b))
    rng.shuffle(pairs)
    chosen = {}
    occupied = set()
    for d,y,a,b in sorted(pairs, key=lambda x:-x[0]):
        if y in chosen or not occupied.isdisjoint(range(a,b+1)):
            continue
        chosen[y] = (d,a,b)
        occupied.update(range(a,b+1))
    deleted = set()
    for d,a,b in chosen.values():
        deleted.update(range(a-d,b+d+1))
    cost = sum(d for d,_,_ in chosen.values())
    assert len(deleted) <= 3*cost
    cap = {}
    for i,y,d in data:
        if i not in records or i in deleted:
            continue
        p = d + rng.randrange(d)
        assert y in chosen and p < 2*chosen[y][0]
        cap[y] = max(cap.get(y,0), p)
    assert sum(cap.values()) <= 2*cost
    return len(pairs), len(records-deleted)


if __name__ == "__main__":
    print("shared-tail coordinate identities:", tail_test())
    rng = Random(12512)
    results = [trial(rng,rng.randrange(5,220)) for _ in range(1400)]
    print("greedy covering checks:", len(results), "candidates:",sum(p for p,_ in results),
          "surviving starts:",sum(t for _,t in results))
    print("PASS: arithmetic and interval selection only")
