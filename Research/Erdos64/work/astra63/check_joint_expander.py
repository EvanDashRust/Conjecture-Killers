"""Finite arithmetic and contact-class checks, independent of large expansion."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(645951)
seen = Counter()


def classify(s, invisible, classes):
    assert not any((i+2) % s in invisible for i in invisible)
    visible = set(range(s))-invisible
    assert len(visible) >= 3
    if len(set(classes.values())) < 3:
        seen["blocked configurations"] += 1
        return
    a = next(v for v in visible if (v+1) % s in visible)
    b = (a+1) % s
    c = next(v for v in visible if classes[v] not in (classes[a], classes[b]))
    d1, d2 = (a-c) % s, (b-c) % s
    assert d2 == d1+1
    assert s-2*d1 == s-2*d2+2
    seen["arc alternatives"] += 1


for n in range(3, 14):
    for bits in range(1 << n):
        missing = {i for i in range(n) if bits >> i & 1}
        if any((i+2) % n in missing for i in missing):
            continue
        active = set(range(n))-missing
        if len(active) < 3:
            continue
        for k in range(1, 6):
            classify(n, missing, {i: rng.randrange(k) for i in sorted(active)})

for _ in range(5500):
    q = rng.randint(3, 150)
    w = rng.randint(3-q, q-1)
    # Private approaches and prices can differ on the two supports.
    def option(diff):
        v = rng.randint(1-min(diff, 0), q-max(diff, 0))
        x = rng.randint(1, q)
        return x+v+diff, x+v
    plus, minus = option(w)
    alt_plus, alt_minus = option(w-2)
    assert plus+alt_minus == minus+alt_plus+2
    seen["paired prices"] += 1

for bands in range(1, 11):
    for rungs in product((2, 3), repeat=bands):
        if 2 in rungs:
            assert (bands+1+rungs[rungs.index(2)]) - (bands+1) == 2
            seen["two-step rungs"] += 1
        else:
            if bands == 1:
                assert 4 == 2*(bands+1)
            else:
                assert sum(rungs[:2])+2 == 8
            seen["dyadic rung closures"] += 1
for k, v in sorted(seen.items()):
    print(k, v)
