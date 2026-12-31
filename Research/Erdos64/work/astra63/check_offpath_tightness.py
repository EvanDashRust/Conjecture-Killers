"""Finite geometric and counting controls for offpath_tightness.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

rng = Random(640157)
checked = Counter()

def arms(x, y, g, tag):
    assert g >= 2
    # Includes one private visit to its hub.
    return [x] + [(tag, i) for i in range(g - 1)] + [y]

def join(*pieces):
    P = [pieces[0][0]]
    for Q in pieces:
        assert P[-1] == Q[0]
        P += Q[1:]
    assert len(set(P)) == len(P)
    return len(P)-1

for n in range(4, 24):
    for a,x,b,z in combinations(range(n), 4):
        p = rng.randrange(2, 27)
        g = rng.randrange(2, 27)
        turn = arms(x,z,p,"y")
        guard = arms(a,b,g,"v")
        c1 = join(range(x+1),turn,range(z,n))
        c2 = join(range(a+1),guard,range(b,x-1,-1),turn,range(z,n))
        assert c1-c2 == 2*x-a-b-g
        checked["physical route reversals"] += 1

def load_loss(colors, k, L, T):
    occ = defaultdict(list)
    load = Counter()
    for i,c in enumerate(colors):
        j, r = divmod(i, L*T)
        r //= T
        occ[j,c].append(r)
        load[c,j,r] += 1
    peaks = {}
    for (c,j,r), f in load.items():
        peaks[c] = max(f, peaks.get(c,0))
    cost = 0
    for arr in occ.values():
        bins = sorted(set(arr))
        for r in arr:
            if r in bins[:1] or r in bins[-2:]:
                cost += 1
            else:
                assert bins[0] < r < bins[-2] < bins[-1]
    assert cost <= 3*k*sum(peaks.values())
    checked["subbin loads"] += 1

def popular(X, n):
    reps = defaultdict(list)
    for i in X:
        for j in X:
            reps[i-j].append((i,j))
    peak = max(Counter(X.values()).values())
    pop = 0
    for d, pairs in reps.items():
        if 4*n*len(pairs) < len(X)**2:
            continue
        pop += 1
        lost = set()
        hits = 0
        for i,j in pairs:
            labels = {X[i],X[j]}
            if labels.isdisjoint(lost):
                hits += 1
                lost.update(labels)
        assert 4*hits*peak >= len(pairs)
        checked["matched popular differences"] += 1
    assert pop*2*n >= len(X)**2

for arr in product(range(3), repeat=8):
    load_loss(arr,2,4,1)
for _ in range(600):
    k,L,T = rng.randrange(1,10),rng.randrange(4,24),rng.randrange(1,9)
    load_loss([rng.randrange(8) for _ in range(k*L*T)],k,L,T)
    n = rng.randrange(6,112)
    popular({i:rng.randrange(8) for i in rng.sample(range(n),rng.randrange(1,n+1))},n)

for test in sorted(checked):
    print(test, checked[test])
