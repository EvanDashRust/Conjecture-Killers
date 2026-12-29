"""Finite controls for paired_strip_parity and the mixed end rule.

The paired passages below are abstract capacities with synthetic costs.
No graph-theoretic existence claim is tested by those capacities.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
from check_gap_parity import trails

rng = Random(644523)
rows = Counter()
mixedrows = Counter()


def matchings(sites):
    if not sites:
        yield ()
        return
    i = min(sites)
    for u in matchings(sites-{i}):
        yield u
    for j in sorted(sites):
        if j > i+1:
            for u in matchings(sites-{i,j}):
                yield ((i,j),)+u


def options(n,pairs):
    ends = [[v for v in range(n+1) if v != i+(k//n)]
            for k in range(2*n) for i in [k%n]]
    for p,r in pairs:
        ends[p] = ends[p+n] = [r]
        ends[r] = ends[r+n] = [p]
    return ends


def mixed_options(n,pairs,alt):
    singles = [e for e in range(n) if all(e not in u for u in pairs)]
    ports = singles + [e+n for e in singles]
    modes = [(x,y) for x in ports for y in ports
             if x%n != y%n and alt[y] == x%n+x//n]
    rng.shuffle(modes)
    chosen = {}
    for x,y in modes:
        if x not in chosen and y not in chosen:
            chosen[y] = x
            chosen[x] = y
            yield x,y


def check(n,pairs,alt,t,mixed):
    changed = {k:bool(flag) for i,a,b,_ in t for k,flag in [(i,a),(i+n,b)]}
    def actual(k):
        return alt[k] if changed[k] else k%n+k//n

    edges = []
    deleted = set()
    consumed = set()
    for p,r in pairs:
        a,b,c,d = [actual(k) for k in (p,p+n,r,r+n)]
        h = {a,b} & {c,d}
        label = (p,p+1,r,r+1)
        rows[tuple(label.index(z) for z in (a,b,c,d))] += 1
        assert len(h) < 2
        if h:
            z, = h
            assert z not in deleted and z not in (0,n)
            deleted.add(z)
            u,v = sorted(set((a,b,c,d))-h)
            assert (u,v) in [(p,p+1),(r,r+1),(p,r+1),(p+1,r),(p+1,r+1)]
            edges.append((u,v,190))
        elif (a,b,c,d) == label:
            edges.extend([(a,b,100),(c,d,100)])
        else:
            assert {a,b} == {p+1,r} and {c,d} == {p,r+1}
            edges.extend([(a,b,95),(c,d,95)])
        consumed |= {p,p+n,r,r+n}

    # Single segments have core length 40, ordinary margins 30,
    # star link cost 2. A mixed rung costs 2 at displacement 10.
    def core(k):
        return n+1+k
    for e in range(n):
        if e not in consumed:
            edges.append((core(e),core(e+n),40))
    for x,y in mixed:
        mixedrows[changed[x],changed[y]] += 1
        if changed[y]:
            if changed[x]:
                edges.append((core(y), actual(y), 20+2+10))
            else:
                z = actual(y)
                assert z == actual(x) and z not in deleted and z not in (0,n)
                deleted.add(z)
                edges.append((core(x), core(y), 20+2+20))
                consumed.add(x)
            consumed.add(y)

    for k in range(2*n):
        if k not in consumed:
            edges.append((core(k),actual(k),2 if changed[k] else 30))

    # Trace the resulting actual path from its first endpoint.
    visited = {0}
    u = total = 0
    while edges:
        first, = [e for e in edges if u in e[:2]]
        edges.remove(first)
        a,b,c = first
        u = b if u == a else a
        assert u not in visited and u not in deleted
        visited.add(u)
        total += c
    assert u == n
    assert visited & set(range(n+1)) == set(range(n+1))-deleted
    assert 0 < 100*n-total <= 60*n


if __name__ == "__main__":
    assert __debug__
    for n in range(2,9):
        cases = count = 0
        for pairs in matchings(set(range(n))):
            opts = options(n,pairs)
            if n <= 4:
                parameters = product(*opts)
            else:
                parameters = ([rng.choice(row) for row in opts] for _ in range(19))
            for alt in parameters:
                cases += 1
                paths = list(trails(alt[:n], alt[n:]))
                assert len(paths) >= 2 and len(paths)%2 == 0
                mixed = list(mixed_options(n,pairs,alt))
                for t in paths:
                    if not any(a or b for _,a,b,_ in t):
                        continue
                    check(n,pairs,alt,t,mixed)
                    count += 1
        print("n",n,"systems",cases,"reroutes",count)
    assert len(rows)==8 and len(mixedrows)==4
    print("paired rows",sorted(rows.items()))
    print("mixed changes",sorted(mixedrows.items()))
