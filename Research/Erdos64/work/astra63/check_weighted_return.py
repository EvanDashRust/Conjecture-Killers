"""Finite controls for the weighted cut, mixed aperture and sharpness example.
Standard library. Assertions must be enabled. Numerical tests are synthetic.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

assert __debug__
R = Random(64402)


def constants():
    assert 2 * (F(3, 4) ** 4) < F(127, 128) ** 4
    assert 2 * (F(15, 16) ** 32) < F(127, 128) ** 128
    assert 2 * F(127, 128) ** 256 < F(4093, 4096) ** 768
    assert F(127, 128) < F(4093, 4096) ** 3
    assert 2**26 + 4 + 63 < 2**27
    print("walk and weighted sum constants verified")


def walk_test():
    # A bundle between each pair in a complete graph. Randomly intersperse
    # the s monotone rungs of the bundles incident to the same base.
    tests = Counter()
    for n in (10, 13, 17):
        for s in (8, 11, 16):
            rows = []
            mate = {}
            for u in range(n):
                row = [v for v in range(n) if v != u for _ in range(s)]
                R.shuffle(row)
                rows.append({v: [i for i, w in enumerate(row) if w == v]
                             for v in range(n) if v != u})
            for u, v in combinations(range(n), 2):
                L, U = rows[u][v], rows[v][u][::R.choice((1, -1))]
                for i, j in zip(L, U):
                    mate[u, i] = (v, j)
                    mate[v, j] = (u, i)
            lo, hi = s // 4 - 1, (3*s+3) // 4 - 1
            for u in range(n):
                r = rows[u]
                good = 0
                for v in r:
                    d = len(r)
                    early = [x for x in r if r[x][lo] < r[v][lo]]
                    late = [x for x in r if r[x][hi] > r[v][hi]]
                    if min(len(early), len(late)) < d // 4:
                        continue
                    good += 1
                    vu = [mate[u, k][1] for k in r[v]]
                    direction = 1 if vu[0] < vu[-1] else -1
                    assert vu == sorted(vu, reverse=direction == -1)
                    for y in rows[v]:
                        if y == u:  # dummy outgoing step
                            continue
                        out = rows[v][y][0]
                        j = sum(direction * a < direction * out for a in vu)
                        usable = early if j * 2 >= s else late
                        assert len(usable)*8 >= d
                        tests["reverse conditionals"] += 1
                        for x in usable:
                            if x == y:
                                continue
                            incoming = r[x][lo if j*2 >= s else hi]
                            i = sum(k < incoming for k in r[v])
                            assert abs(i - j) * 4 >= s
                            span = list(range(i, j)) if i < j else list(range(i-1, j-1, -1))
                            if len(span) % 2 == 0:
                                span.pop()
                            assert len(span) * 8 >= s and len(span) % 2 == 1
                            # Verify every actual rail vertex, including endpoints.
                            seen = set()
                            a, cur = u, incoming
                            for z in span + [None]:
                                end = out if z is None else (r[v][z] if a == u else vu[z])
                                for b in range(min(cur, end), max(cur, end)+1):
                                    assert (a, b) not in seen
                                    seen.add((a,b))
                                if z is not None:
                                    a, cur = mate[a, end]
                            assert a == v
                            tests["simple triple routes"] += 1
                assert 2 * good >= len(r)
                tests["forward conditionals"] += 1
    print("ladder walks", sorted(tests.items()))


def dyadic_inside(lo, hi):
    assert 0 <= lo <= hi
    return (1 << lo.bit_length()) < hi


def base(i, j):
    return (i+j, 4-i-j, 4+i-j, 4-i+j)


def mixed_states():
    # This is a separate exact suffix automaton, not needed in the proof.
    moves = [(i, i, 0, 0) for i in range(3)] + [
        (0, 2, 2, 2), (2, 0, 2, 2), (0, 0, 4, 8), (2, 2, 4, 8)]
    start = (None, 0, 0, ())
    seen, pending = {start}, deque([start])
    trials, failures = 0, 0
    while pending:
        z, l, h, previous = pending.popleft()
        for a, b, low, upper in moves:
            trials += 1
            turn = 0 if z is None else abs(a-z)
            left, right = l+turn, h+2*turn
            suffixes = tuple(sorted(set(previous) | {(left, right, a)}))
            L, H = left+low, right+upper
            if any(dyadic_inside(L-x+q, H-y+2*q)
                   for x, y, i in suffixes for q in base(i, b)):
                failures += 1
                continue
            assert L <= 4 and turn != 1
            state = b, L, H, suffixes
            if state not in seen:
                pending.append(state)
                seen.add(state)
    seen.remove(start)
    histogram = Counter(L for z, L, H, prev in seen)
    assert histogram == Counter({0: 3, 2: 6, 4: 18})
    assert (trials, failures) == (196, 142)
    print("mixed closure", len(seen), "states", sorted(histogram.items()),
          "transitions", trials, "rejects", failures)


def low_up(k, P):
    # Realizable chosen interval arithmetic, with no graph realization claim.
    while True:
        active = R.randint(1, min(5, (k-3)//2))
        signed = k - 2*active
        s = R.randint(1, (signed-1)//2)
        slot = R.randrange(1, k)
        first = R.randint(max(0, active-(k-slot)), min(active, slot))
        remain = active - first
        low_A, low_B = slot, k-slot
        if first == 0:
            x = low_A
        elif remain == 0:
            x = P+s-low_B
        else:
            x = R.choice((low_A, P+s-low_B, P//2+R.randint(-k,k),
                          R.randint(low_A, P+s-low_B)))
        X = 2*x-(slot-2*first)
        delta = signed-2*s
        return s, delta, x, X


def phase_tests():
    tested = Counter()
    for k in (5, 7, 11, 16, 30, 61):
        tau = 1 << (k-1).bit_length()
        P = tau * 2**20
        Q = P // 2
        E = 10*(k+tau+1)
        B = 1000*(k+tau+1)
        assert Q > 170*B and E*64 < P and B+4*k < P-2*k
        for _ in range(1600):
            sa, da, x, X = low_up(k,P)
            sb, db, y, Y = low_up(k,P)
            st, dt, _, _ = low_up(k,P)
            bases = [(x+y,X+Y),
                     (2*P+sa+sb-x-y,4*P-da-db-X-Y),
                     (2*P+sb+st+x-y,4*P-db-dt+X-Y),
                     (2*P+sa+st+y-x,4*P-da-dt+Y-X)]
            assert all(a <= b and abs(b-2*a) <= 3*k for a,b in bases)
            def hit(c,U):
                return any(1 << (a+c-1).bit_length() <= b+U for a,b in bases)
            for q in (2*k, P-2*k, R.randint(2*k,P-2*k)):
                assert hit(q,q)
                tested["fixed forbidden"] += 1
            i = min(range(3),key=lambda a:abs(x-a*Q))
            j = min(range(3),key=lambda a:abs(y-a*Q))
            for c in (1,R.randint(1,2*k),P-1,P,P+R.randint(1,tau),2*P,2*P+1,
                      R.randint(1,3*P)):
                for U in (c, 2*c-min(tau,c), 2*c+1):
                    if U == c and c > P+tau:
                        continue
                    tested["options"] += 1
                    if hit(c,U):
                        continue
                    assert abs(x-i*Q) <= 3*E and abs(y-j*Q) <= 3*E
                    if c < 2*k:
                        assert i == j
                        tested["cheap"] += 1
                    elif abs(c-P) <= B:
                        assert abs(i-j)==2
                        tested["flip"] += 1
                    else:
                        assert i == j and i != 1 and abs(c-2*P) <= B and U >= 4*P-B
                        tested["wide four"] += 1
    assert all(tested[a] for a in ("cheap","flip","wide four"))
    print("four circuit tests", sorted(tested.items()))


def simple_cap():
    # A 60-site small alternative for cutoff eight.
    generators = ((0,4,3,2,1), (4,3,2,1,0), (3,1,4,0,2))
    def mul(x,y):
        return tuple(x[k] for k in y)
    words = [tuple(range(5))]
    ids = {words[0]: 0}
    adj = []
    for x in words:
        row = set()
        for g in generators:
            y = mul(x,g)
            if y not in ids:
                ids[y] = len(words)
                words.append(y)
            row.add(ids[y])
        adj.append(row)
    n = len(words)
    assert n == 60
    assert all(len(adj[i]) == 3 and i not in adj[i] and
               all(i in adj[x] for x in adj[i]) for i in range(n))
    def dist(u, omit):
        cost = {u:0}
        pending = [u]
        for x in pending:
            for v in adj[x]:
                if v not in cost and v not in omit:
                    cost[v] = cost[x]+1
                    pending.append(v)
        return cost
    for remove in combinations(range(n),2):
        start = next(x for x in range(n) if x not in remove)
        assert len(dist(start,remove)) == n-2
    girth=2+min(dist(x,{a})[y] for a in range(n) for x,y in combinations(adj[a],2))
    assert girth == 9
    c16 = (1,5,13,28,54,43,47,23,37,17,36,53,49,24,11,4)
    assert len(set(c16)) == 16 and 0 not in c16
    assert all(a in adj[b] for a,b in zip(c16,c16[1:]+c16[:1]))
    print("small cap",n,"sites, girth",girth,"all",n*(n-1)//2,
          "two-site deletions connected, explicit C16 avoiding port 0")


def split_trace():
    # Labels in a path trace, without using any weight or degree hypotheses.
    count = 0
    for size in range(2,10):
        for seq in product(range(3), repeat=size):
            A, B = seq[0], seq[-1]
            stops = [i for i,v in enumerate(seq) if v==A]
            if B != A:
                stops += [i for i,v in enumerate(seq) if i>stops[-1] and v==B]
            have = max(Counter(seq).values())
            assert len(stops)-1 <= 2*have-1
            assert stops[0]==0 and stops[-1]==len(seq)-1
            assert all(not ({seq[i],seq[j]} & set(seq[i+1:j]))
                       for i,j in zip(stops,stops[1:]))
            count += 1
    print("endpoint trace splits",count)


if __name__ == "__main__":
    constants()
    walk_test()
    mixed_states()
    phase_tests()
    split_trace()
    simple_cap()
    print("Synthetic controls only. No actual counterexample or Lean claim.")
