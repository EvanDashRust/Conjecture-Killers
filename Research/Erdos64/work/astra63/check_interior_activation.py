"""Finite controls for weighted windows, relay radii and deepest-source cuts."""
from collections import Counter
from random import Random

rng = Random(646173)
stats = Counter()


def matching():
    n = rng.randrange(4,70)
    scale = rng.randrange(1,30)
    centers = [scale * j for j in range(n)]
    labels = sorted(rng.sample(range(2*n*scale), rng.randint(1, n)))
    choices = []
    for i in range(n):
        for c in rng.sample(centers, n//2):
            h = rng.choice(labels)
            r = abs(c-h) + scale
            choices.append((r,i,h,c))
    used = {}
    booked = set()
    for r,i,h,c in sorted(choices, reverse=True):
        if h not in used and i not in booked:
            used[h] = r
            booked.add(i)
    for r,i,h,c in choices:
        if i not in booked:
            assert h in used and used[h] >= r and abs(c-h) <= used[h]
    assert 3*sum(used.values()) >= scale * (n//2)
    stats["radius matches"] += 1
    stats["using unassigned-bin cover"] += int(len(booked) < n)


def cover():
    H = rng.randint(4, 15)
    n = rng.randint(20,120)
    centers = sorted(rng.sample(range(n),n//4))
    data = [(rng.randint(H,14*H),j*H) for j in centers]
    chosen = []
    for w,a in sorted(data, reverse=True):
        if not any(max(a,b) <= min(a+w,b+t) for t,b in chosen):
            chosen.append((w,a))
    assert all(any(b-t <= a <= b+2*t for t,b in chosen) for w,a in data)
    assert sum(w for w,a in chosen)*4 >= H*len(data)
    stats["temporal interval covers"] += 1


def test_prefix():
    # The model chain has no arc touching both positions at distance > L.
    # A first hit enters via an arc from before the chosen suffix.
    n = rng.randint(3,25)
    D = rng.randint(1, min(6,n-1))
    entry = rng.randrange(n)
    s = rng.randrange(entry, min(n,entry+D))
    edges = set()
    for r in range(n+1):
        for q in range(r+1,min(n,r+D)+1):
            if rng.random() < .5:
                edges.add((r,q))
    touched = {q for r,q in edges if r < s <= q}
    assert len(touched) <= D
    assert not touched or max(touched) < s + D
    stats["suffix boundary tests"] += 1


def signed_power():
    # Exhaust all price pairs in the indicated size range.
    for x in range(21):
        for z in range(x,38):
            for p in [1,2,4,8,16,32]:
                for q in [1,2,4,8,16,32]:
                    if x+p != z+q:
                        continue
                    assert p + z-x + q == 2*max(p,q)
                    stats["equal-price signatures"] += 1


for _ in range(500):
    cover()
    matching()
    test_prefix()
signed_power()
for key in sorted(stats):
    print(key, stats[key])
