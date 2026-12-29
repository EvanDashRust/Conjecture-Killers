"""Finite checks of short_crossing_reduction and the paid-arm calculations."""

from itertools import combinations, permutations
from math import gcd
from random import Random

rng = Random(642930)


def paths(adj, source, targets, banned, prefix=()):
    if source in targets:
        yield prefix + (source,)
        return
    for nxt in adj[source]:
        if nxt not in banned and nxt not in prefix:
            yield from paths(adj, nxt, targets, banned, prefix+(source,))


def reachable(adj, start, banned):
    if start in banned:
        return set()
    todo = {start}
    seen = set()
    while todo:
        v = todo.pop()
        seen.add(v)
        todo.update(adj[v]-banned-seen)
    return seen


def gate_tests():
    total = 0
    rank = [0]*3
    for d in range(2, 8):
        possible = [(x,y) for x,y in combinations(range(d+1), 2) if y != x+1]
        masks = range(1 << len(possible)) if d <= 5 else [rng.randrange(1 << len(possible)) for _ in range(150)]
        for mask in masks:
            adj = [set() for _ in range(d+1)]
            for x, y in [(i,i+1) for i in range(d)] + [e for j,e in enumerate(possible) if mask >> j & 1]:
                adj[x].add(y)
                adj[y].add(x)
            for z in range(1, 1 << (d-1)):
                portals = {i for i in range(1,d) if z >> (i-1) & 1}
                targets = portals | {d}
                gate = max(i for i in range(1,d+1) if not reachable(adj, 1, {0,i}) & targets)
                assert gate <= min(portals)
                chamber = reachable(adj, 1, {0, gate})
                assert not chamber & targets
                assert all((adj[x]-chamber) <= {0, gate} for x in chamber)
                assert set(range(1, gate)) <= chamber
                assert not set(range(gate, d+1)) & chamber
                forbidden = chamber | {0}
                ok = False
                for q in paths(adj, gate, {d}, forbidden):
                    if reachable(adj, gate, forbidden | set(q[1:])) & portals:
                        ok = True
                        break
                assert ok
                rank[0 if gate == 1 else 1 if gate in portals else 2] += 1
                total += 1
    return total, rank


def matching(names):
    if not names:
        yield ()
        return
    a = names[0]
    for i in range(1, len(names)):
        b = names[i]
        for old in matching(names[1:i]+names[i+1:]):
            yield ((a,b),)+old


def disjoint(x,y,z,w):
    return max(x,y) < min(z,w) or max(z,w) < min(x,y)


def turn_tests():
    classes = [0,0,0]
    # With six paired contacts besides the arrival, two of one class suffice.
    for lines in matching(tuple(range(14))):
        for i,(b,c) in enumerate(lines):
            more_b = sorted((u,v) for u,v in lines if u > b)
            less_c = sorted((v,u) for u,v in lines if v < c)
            if len(more_b) >= 2:
                (u,v),(w,z) = more_b[:2]
                assert disjoint(b,u,v,z)
                classes[0] += 1
            elif len(less_c) >= 2:
                (v,u),(z,w) = less_c[-1],less_c[-2]
                assert disjoint(c,v,u,w)
                classes[1] += 1
            else:
                enclosing = sorted((v,u) for u,v in lines if u < b < c < v)
                (v,u),(z,w) = enclosing[:2]
                assert disjoint(b,u,v,z)
                classes[2] += 1
    return classes


def all_prices(prices):
    return {kind : sum(prices[i] for i in kind) for kind in [(0,1),(0,2),(1,2)]}


def identity_tests():
    cnt = [0,0,0]
    for positions in matching(tuple(range(10))):
        for order in permutations(positions):
            ok = False
            for i,j,k in combinations(range(5), 3):
                for reverse in (False, True):
                    u = [r[reverse] for r in order]
                    v = [r[not reverse] for r in order]
                    if not disjoint(u[i],u[j],v[j],v[k]):
                        continue
                    arms = {t: all_prices((3,rng.randint(1,30),rng.randint(1,30))) for t in [i,j,k]}
                    a,b = rng.randint(1,50), rng.randint(1,50)
                    ij = arms[i][0,1] + abs(u[i]-u[j]) + arms[j][0,1] - a
                    jk = arms[j][0,2] + abs(v[j]-v[k]) + arms[k][0,2] - b
                    ik = arms[i][0,1] + abs(u[i]-u[j]) + arms[j][1,2] + abs(v[j]-v[k]) + arms[k][0,2] - a - b
                    assert ij+jk-ik == 6
                    ok = True
                    break
                if ok:
                    break
            assert ok
            cnt[0] += 1
    for _ in range(5000):
        a,b,g = (rng.randint(1,50) for _ in range(3))
        i,j = [all_prices((3,rng.randint(1,30),rng.randint(1,30))) for _ in range(2)]
        first = i[0,1] + g + j[0,1]-a
        second = j[0,2]-b
        both = i[0,1] + g + j[1,2]-a-b
        assert first + second - both == 6
        cnt[1] += 1
        h = rng.randint(1,50)
        assert (6+g-a)+(6+h-b)-(6+g+h-a-b) == 6
        cnt[2] += 1
    return cnt


def residue_tests():
    tests = 0
    for w in range(2,100,2):
        cases = {(6,)}
        for arm1 in range(1,10):
            for arm2 in range(arm1,10):
                for a,b,c in permutations((arm1,arm2,3)):
                    cases.add((2*(a+b), 2*(a+c), 2*(a+b+c)))
        for increments in cases:
            g = gcd(w, *increments)
            assert g in {2,6}
            visited = {0}
            queue = [0]
            for x in queue:
                for s in increments:
                    y = (x+s) % w
                    if y not in visited:
                        visited.add(y)
                        queue.append(y)
            assert visited == set(range(0,w,g))
            for initial in range(0,w,2):
                exp = rng.randrange(20,150)
                cap = rng.randrange(1 << exp, 2 << exp)
                powers = (1 << (exp+1), 1 << (exp+2))
                assert all(cap <= p <= 4*cap for p in powers)
                assert any((p-initial-delta) % w in visited for p in powers for delta in (0,2))
                tests += 1
    return tests


def ledger():
    assert 60000000 < 10**8
    assert 30000*500 < 40000000
    assert 150*100 < 24000
    assert 1*100 < 120
    assert 990-4*14 > 120+4
    assert 3*14 + 2*120 < 990
    assert 14+5 < 26
    assert 3*14 + 14+36+1 < 100
    assert 100+5 < 120+2
    assert 100000 * 0.001 > 43
    for j in (1000, 5000, 10000, 100000):
        # All quantities here are base-two logarithms.
        for b, u in [(400000*j,j**3),(j**4,j**10)]:
            assert b+j+u+2*j < j**20
            assert u > b + 2*j
    for u in (100, 1000, 10000):
        for b in (10, 25, 30):
            for f in (2, 3, 5):
                m = 100*u*b*f
                # At least half of M/(BF) surviving constructions and an arbitrary list cap U.
                needed = m//(2*b*f)
                lists = (needed+u-1)//u
                assert lists >= m/(2*b*f*u)
                assert lists < m/(2*b*f)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("gate tests and three gate classes", *gate_tests())
    print("ordered turns on the repeated bin", *turn_tests())
    print("three single-rail identities", *identity_tests())
    print("residue and endpoint checks", residue_tests())
    ledger()
    print("exponent ledger OK")
