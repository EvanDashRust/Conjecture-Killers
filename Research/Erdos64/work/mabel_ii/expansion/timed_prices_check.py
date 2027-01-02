"""Finite interfaces for keeping long-duration auxiliary sites on a trajectory."""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng = Random(640038)
counts = Counter()


def energy():
    for m in (1, 4, 8, 12):
        for _ in range(200):
            x = [F(rng.randint(0, 12), 12) for i in range(m)]
            y = x.copy()
            rec = []
            for i in range(m):
                for j in range(i, m):
                    if rng.randrange(4) == 0:
                        rec.append((min(x[i], x[j]), i, j, True))
                    if i != j and rng.randrange(4) == 0:
                        rec.append((abs(x[i] - x[j]), i, j, False))
            rec.sort(reverse=True)
            paid, cover, taken = {}, {}, set()
            for e in rec:
                a, i, j, active = e
                if not taken.intersection((i, j)):
                    paid[e] = set()
                    cover[i] = cover[j] = e
                    taken.update((i, j))
                    if not active:
                        y[i] = y[j] = (x[i]+x[j])/2
                    else:
                        hist = {v: x[v]*F(rng.randint(0, 5), 5) for v in {i,j}}
                        repeated = [v for v in hist if hist[v] >= a/2]
                        if repeated:
                            v = repeated[0]
                            y[v] -= hist[v]
                            counts['repeated ends'] += a > 0
                        else:
                            for v in hist:
                                assert x[v]-hist[v] >= a/2
                                y[v] -= a/2
                            counts['partial exchanges'] += a > 0
                f = max(cover[v] for v in {i, j} if v in cover)
                assert f[0] >= a
                for k in range(1, 13):
                    hi = x[i] >= F(k, 12)
                    hj = x[j] >= F(k, 12)
                    if ((hi and hj) if active else (hi != hj)):
                        paid[f].add(k)
            assert all(len(s) <= 60*f[0] for f,s in paid.items())
            assert sum(p*p - q*q for p,q in zip(x,y)) >= sum(e[0]**2 for e in paid)/2
            assert all(0 <= p <= 1 for p in y)
            counts['weighted covers'] += 1


def physical():
    L, T, j = 24, 12, 6
    for trial in range(30):
        H = T*L
        gates = {}
        rails = []
        # On the last two rails keep gates crossing interior boundaries.
        # The auxiliary owner itself takes turns outside these durations.
        for i in range(j):
            rail, a = [], 0
            while a < H:
                if i == 5 and a == 2*L+3:
                    b = 9*L+20
                elif i == 4 and a in (3, 6*L+3):
                    b = a + 5*L + 17
                else:
                    b = a+1
                v = (i,a)
                gates[v] = (a,b)
                rail.append(v)
                a = b
            rails.append(rail)
        # Paths are pairs of an actual route and a tuple of service records.
        # Ordinary updates split each route, auxiliary updates remember visits.
        live = [[(F(1), (), ())] for i in range(j)]
        for z in range(T):
            left, right = z*L, (z+1)*L
            full = [[v for v in rail if left<=gates[v][0] and gates[v][1]<=right] for rail in rails]
            heads = [[v for v in rail if left<=gates[v][0]<right] for rail in rails]
            good = [i for i in range(j) if len(full[i]) >= 13]
            rng.shuffle(good)
            aux = [v for v,(s,t) in gates.items() if s<=left+7 and t>=left+17 and t-s>L]
            outgoing = [[] for i in range(j)]
            for i in range(j):
                if i not in good:
                    outgoing[i] = [(m,p+tuple(heads[i]),r) for m,p,r in live[i]]
            while good:
                i = good.pop()
                k = i if not good or rng.randrange(4)==0 else good.pop()
                A = [v for v in aux if v[0] not in (i,k)]
                y = rng.choice(A) if A and (i==k or rng.randrange(6)) else None
                if y is None and i == k:
                    outgoing[i] = [(m,p+tuple(heads[i]),r) for m,p,r in live[i]]
                    continue
                piv = {i:full[i][7], k:full[k][7]}
                last = full[k][11] if i == k else piv[k]
                repeated = {v:sum(m for m,p,_ in live[v] if y in p) for v in {i,k}}
                if y is not None and max(repeated.values()) >= F(1,2):
                    v = max(repeated, key=repeated.get)
                    for u in {i,k}:
                        for m,p,r in live[u]:
                            if u == v and y in p:
                                r += ((z, y, piv[u]),)
                            outgoing[u].append((m, p+tuple(heads[u]), r))
                    continue
                for u in {i,k}:
                    dest = k if u == i else i
                    q = F(1,2)
                    x1 = piv[u]
                    x2 = last if dest == k else piv[dest]
                    for m,p,r in live[u]:
                        f = m/2 if y is None else (min(q,m) if y not in p else 0)
                        if f:
                            mid = () if y is None else ((-1,z),y,(-2,z))
                            new = (p + tuple(heads[u][:heads[u].index(x1)+1])
                                   + mid + tuple(heads[dest][heads[dest].index(x2):]))
                            outgoing[dest].append((f,new,r))
                            q -= f
                            counts['auxiliary prefixes'] += y is not None
                        if m > f:
                            outgoing[u].append((m-f,p+tuple(heads[u]),r))
                    assert q == 0
            live = outgoing
            assert all(sum(m for m,p,r in v)==1 for v in live)
        for v in live:
            for m,p,r in v:
                assert len(set(p)) == len(p) and m > 0
                assert p[0][1] == 0 and gates[p[-1]][1] == H
                right = set()
                for z,y,x in r:
                    assert x not in right
                    right.add(x)
                    a, b = p.index(y), p.index(x)
                    assert a < b and p[a-1][0] == -1
                    for aug in (1,2):
                        ear = tuple((-3-z,i) for i in range(aug))
                        alt = p[:a+1]+ear+p[b:]
                        assert len(set(alt)) == len(alt)
                        counts['actual ear options'] += 1
                counts['simple trajectories'] += 1
    assert counts['actual ear options'] > 100

def rates():
    for e in range(115,501):
        # fixed log-n exponent sigma as the unit.
        theta = e-100
        for tau in (1, theta-1):
            assert tau < theta and theta > 6
            assert theta + 80 < e-2 and e-2 >= 12*8
            assert e-2-2*8 > theta
            counts['strict timing budgets'] += 1
    for d in (F(1,100), F(1,30), F(1,10), F(12,100)):
        for sig in (F(1),F(1,2)):
            for mu in (F(t,100) for t in range(1,100)):
                if 2*d < sig*mu*(1-mu):
                    a = (mu+1-2*d/(sig*mu))/2
                    gamma = (a-mu)/(2*(1-mu))
                    assert mu < (a-gamma)/(1-gamma)
                    assert 2*d < sig*mu*(1-a)
                    counts['degree and lower exponents'] += 1


if __name__ == '__main__':
    energy()
    physical()
    rates()
    for k,v in sorted(counts.items()):
        print(k,v)
