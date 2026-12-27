"""Independent controls for chorded_hexagons.md, using the release test driver.
Requires check_chorded_hexagons.py and check_hexagon_parallel.py.
No search over host graphs, and no trial change of the proof's cutoffs.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import check_chorded_hexagons as source


def angle(x, y):
    return str(3-abs((x-y) % 6-3))


def name(site, x, y):
    if site == 'H':
        return angle(x, y)
    assert x != y
    return {13:'r', 15:'r', 34:'a', 45:'a', 14:'s', 35:'w'}[10*min(x,y)+max(x,y)]


def derive_menus():
    out = {}
    for site, ports in [('H', range(6)), ('R', (1, 3, 4, 5))]:
        g = [{(v-1) % 6, (v+1) % 6} for v in range(6)]
        if site == "R":
            g[0].add(2)
            g[2].add(0)
        for x, y in combinations(ports, 2):
            lengths = set()
            pending = [(x, 1 << x)]
            while pending:
                now, mask = pending.pop()
                if now == y:
                    lengths.add(mask.bit_count())
                else:
                    pending.extend((nxt, mask | 1 << nxt) for nxt in g[now]
                                   if not (mask >> nxt & 1))
            values = tuple(sorted(lengths))
            assert out.setdefault(name(site, x, y), values) == values
    assert out == source.M
    return out


M = derive_menus()
calls = Counter()


def power(n):
    return n >= 4 and n & (n-1) == 0


@lru_cache(None)
def sums(k, z, a, word):
    assert 0 <= z <= k and a >= 0
    if word:
        previous = sums(k, z, a, word[1:])
        menu = M[word[0]]
    elif a:
        previous = sums(k, z, a-1, "")
        menu = M['a']
    elif z:
        previous = sums(k-1, z-1, 0, "")
        menu = M['2']
    elif k:
        previous = sums(k-1, 0, 0, "")
        menu = M['1']
    else:
        return frozenset({0})
    return frozenset(x+y for x in previous for y in menu)


@lru_cache(None)
def bounds(k, z, a, word):
    L = 2*k + z + 2*a + sum(min(M[z]) for z in word)
    U = 6*k - z + 6*a + sum(max(M[z]) for z in word)
    return L,U


@lru_cache(131072)
def antidyadic(k, z, a, r, word):
    word = ''.join(sorted(word))
    if r:
        lo, hi = bounds(k, z, a, word)
        return (1 << ((hi + 6*r).bit_length()-1)) < lo + 3*r
    return not any(map(power, sums(k, z, a, word)))


@lru_cache(None)
def lost(k, z, a, word):
    """Intersect the inequalities D<lo+3r<=hi+6r<2D directly for r>=1."""
    lo, hi = bounds(k, z, a, word)
    assert lo <= 256
    out = set()
    if antidyadic(k, z, a, 0, word):
        out.add(0)
    if hi+2 < 2*lo:
        for exponent in range(2, 16):
            D = 1 << exponent
            lower = max(1, (D-lo)//3 + 1)
            upper = (2*D-1-hi)//6
            out.update(range(lower, upper+1))
    return tuple(sorted(out))


@lru_cache(None)
def phase(p, k):
    # Read H turns from the test boundary toward the old endpoint.
    # State q=0 means a free next H turn, else q is compulsory.
    states = {(p, 0)}
    for _ in range(k):
        nexts = set()
        for q, z in states:
            if q:
                nexts.add((0, z+int(q == 2)))
            else:
                nexts.update(((2, z), (1, z+1)))
        states = nexts
    return sorted(states)


def tips():
    for younger, older in product((0,), (1,2)):
        for landing in range(1, 6):
            yield 'H', younger, older, landing
    for younger, older, landing in product((1,4,3),(1,4,3,5),(1,4,3,5)):
        if younger in (older, landing) or name('R',younger,older) not in ('r','a'):
            continue
        yield 'R', younger, older, landing


source_rows = source.rows


@lru_cache(None)
def rows(p, extra):
    verified = set()
    for site, u, t, f in tips():
        through = name(site,u,t)
        turn = name(site,u,f)
        word = ''.join(sorted(extra+turn))
        for k in range(60):
            for compulsory, z in phase(p, k):
                if site == 'H':
                    if compulsory and t != compulsory:
                        continue
                if f == t and (site == 'R' or compulsory):
                    continue
                for a in range(13):
                    for r in lost(k, z, a, word):
                        verified.add(source.Row(k,z,a,r,site,u,t,f,through,turn))
    orig = source_rows(p,extra)
    assert verified == set(orig) and len(verified) == len(orig), (p,extra)
    calls['distinct row families'] += 1
    calls['rows compared'] += len(orig)
    return orig


def joint(x, y, branches):
    calls['joint price checks'] += 1
    if x.age > y.age:
        x,y = y,x
    if x.age == y.age:
        if x[:7] != y[:7] or x.f == y.f:
            return False
        return antidyadic(0,0,0,0,branches+name(x.site,x.f,y.f))
    if x.f == x.t:
        return False
    counts = (y.k-x.k-int(x.site=='H'), y.z-x.z-int(x.w=='2'),
              y.a-x.a-int(x.w=='a'), y.r-x.r-int(x.w=='r'))
    if min(counts)<0 or counts[0]<counts[1]:
        return False
    assert sum(counts[i] for i in (0,2,3)) == y.age-x.age-1
    return antidyadic(*counts,branches+name(x.site,x.f,x.t)+name(y.site,y.u,y.f))


def single(x, extra):
    return not antidyadic(x.k,x.z,x.a,x.r,extra+x.j)


def support_basis(links):
    # Links include single-edge 02 chords as loops at the level of sites.
    forest = {}
    basis = []
    for j, (pair, _) in enumerate(links):
        s, t = pair[0][0], pair[1][0]
        forest.setdefault(s, [])
        forest.setdefault(t, [])
        queue = [(s, 1 << j)]
        used = {s}
        for v, mask in queue:
            if v == t:
                basis.append(mask)
                break
            for w, k in forest[v]:
                if w not in used:
                    used.add(w)
                    queue.append((w, mask | 1 << k))
        else:
            forest[s].append((t,j))
            forest[t].append((s,j))
    active = [0]
    for b in basis:
        more = [b ^ c for c in active]
        yield from more
        active.extend(more)


def feasible(links):
    for support in support_basis(links):
        sites = {}
        k = z = a = r = cost = 0
        for e, (pair, terms) in enumerate(links):
            if support >> e & 1:
                cost += 1
                if terms:
                    k += terms[0]
                    z += terms[1]
                    a += terms[2]
                    r += terms[3]
                for v, x in pair:
                    sites.setdefault(v, []).append((x, e))
        fixed = []
        variable = []
        simple = []
        for sockets in sites.values():
            assert len(sockets) in (2,4,6)
            sockets.sort()
            if len(sockets) == 2:
                (x,u), (y,v) = sockets
                fixed.append((u,v))
                simple.append(angle(x,y))
                cost -= 1  # its internal rim path is turn-price minus 1
            else:
                options = []
                for order in (sockets,sockets[1:]+sockets[:1]):
                    weight, parts = 0, []
                    for (x,u), (y,v) in zip(order[::2],order[1::2]):
                        weight += (y-x)%6
                        parts.append((u,v))
                    options.append((weight,parts))
                variable.append(options)
        for choice in product(*variable):
            extra = cost + sum(x for x, _ in choice)
            pairing = fixed + [pair for _, group in choice for pair in group]
            reached = {pairing[0][0]}
            while True:
                n0 = len(reached)
                for i, j in pairing:
                    if i in reached or j in reached:
                        reached.update((i,j))
                if n0 == len(reached):
                    break
            if len(reached) != support.bit_count():
                continue
            word = ''.join(sorted(simple))
            if r:
                lo, hi = bounds(k,z,a,word)
                if 1 << ((hi+extra+6*r).bit_length()-1) >= lo+extra+3*r:
                    return True
            elif any(power(t+extra) for t in sums(k,z,a,word)):
                return True
    return False


def construct(marks, joins, extras):
    links = [((x,y), None) for x,y in joins]
    sites = extras | {i:x.site for i,x in marks.items()}
    for i,name0 in sites.items():
        if name0 == 'R':
            links.append((((i,0),(i,2)), None))
    ages = sorted(marks)
    for i,j in zip(ages, ages[1:]):
        x,y = marks[i],marks[j]
        counts = (y.k-x.k-int(i>0 and x.site=='H'), y.z-x.z-int(x.w=='2'),
                  y.a-x.a-int(x.w=='a'), y.r-x.r-int(x.w=='r'))
        assert min(counts)>=0 and counts[0]>=counts[1]
        assert 1+counts[0]+counts[2]+counts[3] == j-i
        links.append((((i,x.t),(j,y.u)), counts))
    endpoints = [v for pair,_ in links for v in pair]
    assert len(set(endpoints)) == len(endpoints)
    return links


source_physical = source.physical


def physical(marks, joins, extras):
    calls['physical diagrams'] += 1
    result = feasible(construct(marks, joins, extras))
    assert result == source_physical(marks,joins,extras)

    # Test a simultaneous expansion of the top representative levels.
    levels = {}
    for i, x in marks.items():
        if 3*x.r <= 515:
            levels[i] = 0
            continue
        D = 1 << ((3*x.r+259).bit_length()-1)
        assert D >= 1024 and -259 <= 3*x.r-D <= 3
        levels[i] = D
    top = max(levels.values())
    if top >= 16384:
        assert set(levels.values()) <= {0,top//2,top}
        def change(v):
            return v + levels.get(v,0)
        new = {change(i):x._replace(r=x.r+levels[i]) for i,x in marks.items()}
        moved = [((change(v),x), (change(w),y)) for (v,x),(w,y) in joins]
        # Multiplying each nonzero label by 4 adds D to its r count.
        assert result == feasible(construct(new,moved,extras))
        calls['physical fourfold lifts'] += 1
    return result


def main():
    source.rows = rows
    source.single = single
    source.joint = joint
    source.physical = physical
    source.run()
    for k,v in sorted(calls.items()):
        print(k, v)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
