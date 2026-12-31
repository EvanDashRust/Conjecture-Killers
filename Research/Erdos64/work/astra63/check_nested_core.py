"""Finite tests of the nested-core interval proof. No proof assistant is used."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

RNG = Random(635031)
totals = Counter()


def congruent_chords():
    # All admissible ordered chord families, up to twelve lattice sites.
    # Repeated right tips are allowed. Left tips are different and never right tips.
    for mod in range(2, 7):
        n = 12

        def advance(x, data, targets):
            if x == n:
                totals["complete_chord_lists"] += 1
                for i, j in combinations(range(n), 2):
                    assert mod * sum(i <= a and b <= j for a, b in data) <= j-i
                return
            advance(x+1, data, targets)
            if x in targets:
                return
            for y in range(x+mod, n, mod):
                if all(not (a < x < b < y) or (b-x) % mod == 0 for a, b in data):
                    advance(x+1, data+[(x,y)], targets | {y})

        advance(0, [], set())


def route(m, bills, sections):
    # Integer rail and one private star per record, multi-edge prices positive.
    # section (u,v,seq) replaces [u,v] by a listed order of visits.
    visits = [0]
    last = 0
    for u,v,seq in sorted(sections):
        assert last <= u < v <= m
        assert seq[0] == u and seq[-1] == v
        visits.extend(range(last+1, u+1))
        visits.extend(seq[1:])
        last = v
    visits.extend(range(last+1, m+1))
    assert len(visits) == len(set(visits))
    cost = 0
    for i,j in zip(visits, visits[1:]):
        if min(i,j) < 0:
            assert max(i,j) >= 0
            cost += bills[min(i,j)][max(i,j)]
        else:
            assert abs(j-i) == 1
            cost += 1
    totals["actual_paths"] += 1
    return m-cost


def leg(i,a,b):
    return a,b,[a,i,b]


def interlace(m, bills, i, a, b, j, u, v):
    assert i != j and a < u < b < v
    turn = [a,i,b]+list(range(b-1,u-1,-1))+[j,v]
    p = route(m,bills,[leg(i,a,b)])
    q = route(m,bills,[leg(j,u,v)])
    sr = route(m,bills,[(a,v,turn)])
    assert p+q-sr == 2*(b-u)
    totals["strict_crossings"] += 1
    return p+q-sr


def random_rail():
    # Generate one orientation class. A left endpoint may equal its own x.
    m = RNG.randrange(22, 85)
    count = RNG.randrange(2, m//2)
    starts = sorted(RNG.sample(range(m-7), count))
    labels = sorted(set(range(m+1))-set(starts))
    bills, records = {}, {}
    for k,x in enumerate(starts,1):
        i = -k
        left = [a for a in labels if a < x]
        right = [b for b in labels if b > x]
        if len(right) < 4:
            continue
        a = RNG.choice(left+[x])
        b,c,d,r = sorted(RNG.sample(right, 4))
        records[i] = x,a,b,c,d,r
        bills[i] = {v:RNG.randint(1, 20) for v in {x,a,b,c,d,r}}
    totals["rail_samples"] += 1
    for cut in RNG.sample(range(m),5):
        core, wing = [], []
        for i,(x,a,b,c,d,r) in records.items():
            if x <= cut < r:
                (core if b > cut else wing).append(i)
        previous, sec, codes = None, [], []
        for i in core:
            x,a,b,c,d,r = records[i]
            if previous is not None and records[previous][2] < r:
                xp,_,bp,*_ = records[previous]
                codes.append(interlace(m,bills,previous,xp,bp,i,x,r))
            else:
                choices = [(u,v) for u,v in combinations([c,d,r],2)
                           if bills[i][u]+bills[i][v] != v-u]
                assert choices
                u,v = RNG.choice(choices)
                sec.append(leg(i,u,v))
                totals["outer_triples"] += 1
            if previous is None or b < records[previous][2]:
                previous = i
        assert all(a > b for a,b in zip(codes,codes[1:]))
        assert route(m,bills,sec) == sum(route(m,bills,[s]) for s in sec)

        def covered(family):
            return set().union(*(set(range(records[i][1],records[i][2]+1))
                                 for i in family))

        kept = set(wing)
        for i in wing:
            if covered(kept-{i}) == covered(kept):
                kept.remove(i)
        order = sorted(kept,key=lambda i:records[i][1])
        for i,j in zip(order,order[2:]):
            assert records[i][2] < records[j][1]
        keep = max((order[::2],order[1::2]),
                   key=lambda group:sum(records[j][0] in covered(group) for j in wing))
        assert 2*sum(records[j][0] in covered(keep) for j in wing) >= len(wing)
        terms = []
        eps = Fraction(1)
        for i in keep:
            x,a,b,*_ = records[i]
            # This test uses the best single excursion inside each core.
            opts = sorted(set((u,v) for u,v in combinations(sorted({a,x,b}),2)))
            opts = [(0, None)]+[(route(m,bills,[leg(i,u,v)]),leg(i,u,v)) for u,v in opts]
            mx = max(opts,key=lambda pair:pair[0])
            mn = min(opts,key=lambda pair:pair[0])
            if mx[0] == mn[0]:
                # An exact two-contact core is outside the width hypothesis.
                terms = None
                break
            eps = min(eps,Fraction(mx[0]-mn[0],b-a))
            terms.append((i,mx,mn))
        if not terms:
            continue
        ceil = (3*eps.denominator+eps.numerator-1)//eps.numerator
        positive, negative, translated = [], [], []
        for i,mx,mn in terms:
            x,a,b,*_ = records[i]
            delta = route(m,bills,positive)-route(m,bills,negative)
            local = []
            for j in wing:
                if j == i:
                    continue
                xx,_,_,_,_,rr = records[j]
                if a <= xx <= b:
                    diff = interlace(m,bills,i,a,b,j,xx,rr)
                    local.append(ceil*delta+diff)
            if local and translated:
                assert min(local) > max(translated)
            translated.extend(local)
            if mx[1]:
                positive.append(mx[1])
            if mn[1]:
                negative.append(mn[1])
        assert len(translated) == len(set(translated))
        totals["translated_codes"] += len(translated)
        totals["wing_tests"] += 1


def two_rails():
    # Two internally separate rails and disjoint rungs with ties allowed.
    # Compare end damage to the exact longest through path in this finite system.
    a = RNG.randrange(2,13)
    b = RNG.randrange(2,13)
    graph = {}

    def edge(x,y,p):
        graph.setdefault(x,[]).append((y,p))
        graph.setdefault(y,[]).append((x,p))

    l = [0]+list(range(1,a))+[100]
    t = [0]+list(range(-1,-b,-1))+[100]
    for rail in [l,t]:
        for u,v in zip(rail,rail[1:]):
            edge(u,v,1)
    rungs = set()
    for _ in range(RNG.randint(0,8)):
        u,v = RNG.choice(l[1:-1]),RNG.choice(t[1:-1])
        if (u,v) not in rungs:
            edge(u,v,RNG.randint(1,4))
            rungs.add((u,v))

    def walk(u, seen):
        if u == 100:
            return 0
        return max([-10**6]+[p+walk(v,seen | {v}) for v,p in graph[u] if v not in seen])

    high = walk(0,{0})
    assert len({v for _,v in rungs}) <= 3*(2*high-a-b)
    assert len({u for u,_ in rungs}) <= 3*(2*high-a-b)
    totals["rail_damage_samples"] += 1


def end_damage():
    for T,t,D,i,p in product(range(1,15),range(2,15),range(1,12),range(1,14),range(1,9)):
        if i >= t:
            continue
        s = max(abs(t-T),abs(i+p-D),abs(t-i+p-D-T))
        assert 2*i <= 3*s
        totals["opposite_side_tests"] += 1


def induction():
    for n in range(101,4001):
        for s in (0,n//100):
            for n1 in (n//2-s, n-n//2):
                n2 = n-s-n1
                assert 47*n <= 100*min(n1,n2) <= 100*max(n1,n2) <= 51*n
                assert 3*99**2*n > 100**2*(3*n1+2*n2)
                assert 9**4*n > 10**4*n1
                totals["median_splits"] += 1


if __name__ == "__main__":
    congruent_chords()
    for _ in range(1600):
        random_rail()
    for _ in range(1500):
        two_rails()
    end_damage()
    induction()
    for key in sorted(totals):
        print(key, totals[key])
