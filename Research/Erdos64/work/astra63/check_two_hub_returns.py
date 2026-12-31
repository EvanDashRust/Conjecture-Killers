"""Local controls for two_hub_trees, two_hub_odd_blocks,
two_hub_unit_blocks, and bounded_blocks_after_hubs.
Python 3.10+, assertions enabled. No graph packages.
"""
from itertools import combinations, product, combinations_with_replacement
from collections import Counter
from fractions import Fraction
from random import Random

rng = Random(4224671)
counts = Counter()


def components(g, vertices):
    remaining = set(vertices)
    while remaining:
        reached = {remaining.pop()}
        stack = list(reached)
        while stack:
            v = stack.pop()
            for z in g[v] & remaining:
                stack.append(z)
                reached.add(z)
                remaining.remove(z)
        yield reached


def edge(g, u, v):
    g[u].add(v)
    g[v].add(u)


def prices(g, s, t):
    # No other pole (0,1,2) internally.
    ans = set()
    def go(v, seen):
        for w in g[v] - seen:
            if w == t:
                ans.add(len(seen))
            elif w >= 3:
                go(w,seen | {w})
    go(s,{s})
    return ans


def cycles(g):
    ans = set()
    def go(first, v, seen):
        for w in g[v]:
            if w == first and len(seen) >= 3:
                ans.add(len(seen))
            if w > first and w not in seen:
                go(first,w,seen|{w})
    for s in range(len(g)):
        go(s,s,{s})
    return ans


def sumset(A,B):
    return {a+b for a,b in product(A,B)}


def copies():
    # Enumerate all connected open interiors of order 1..3 and
    # nonempty attachment subsets at the three named poles. For
    # connectivity test precisely the surviving-pole condition.
    for n in (1,2,3):
        interior = list(range(3,n+3))
        edges = list(combinations(interior,2))
        for mask in range(1 << len(edges)):
            base = [set() for _ in range(n+3)]
            for i,(u,v) in enumerate(edges):
                if (mask >> i)&1:
                    edge(base,u,v)
            if len(list(components(base,interior))) != 1:
                continue
            for adj in product(range(1,1<<n),repeat=3):
                g = [s.copy() for s in base]
                for i in range(3):
                    for j in range(n):
                        if (adj[i] >> j)&1:
                            edge(g,i,j+3)
                h = [set() for _ in range(3*n+3)]
                for j in range(3):
                    for u in range(len(g)):
                        for v in g[u]:
                            if u<v:
                                edge(h,u if u<3 else u+j*n,v+j*n)
                p,q,r = prices(g,0,1),prices(g,0,2),prices(g,1,2)
                expected = (cycles(g) | sumset(p,p) | sumset(q,q) |
                            sumset(r,r) | sumset(sumset(p,q),r))
                assert cycles(h) == expected
                counts["three-copy spectra"] += 1
                if all(len(g[u] & {0,1,2}) <= 1 for u in interior):
                    merger = [set() for _ in range(n+1)]
                    for u in range(len(g)):
                        for v in g[u]:
                            if u<v:
                                edge(merger,0 if u<3 else u-2,v-2)
                    single = set()
                    for retained in range(3):
                        single |= cycles([nbrs & (set(interior)|{retained}) if
                                          i in interior or i==retained else set()
                                          for i,nbrs in enumerate(g)])
                    assert cycles(merger) == single | p | q | r
                    counts["three-pole single-copy fusions"] += 1
                V = set(range(len(g)))
                if all(all(c & {0,1,2} for c in components(g,V-set(pair)))
                       for pair in combinations(V,2)):
                    W = set(range(len(h)))
                    assert all(len(list(components(h,W-set(pair))))==1
                               for pair in combinations(W,2))
                    counts["three-copy connectivity"] += 1


def coordinate_controls():
    for a in range(80):
        for b in range(80):
            assert 3*max(2*a,a+2*b) >= 4*(a+b)
            counts["two-color union bounds"] += 1
    for i,j in combinations(range(11),2):
        for b,x,c,y in product(range(1,13),repeat=4):
            # At position i take x at one hub, b at the other.
            # A second copy supplies a crossing c. At j take y
            # at the first hub.
            if i+x == j+y and (x+b+c).bit_count()==1:
                assert j-i+y+b+c == x+b+c
                counts["cross-color collisions"] += 1
            if i+x == j+y and (x+b).bit_count()==1:
                assert j-i+y+b == x+b
                counts["same-color collisions"] += 1
    for m in range(16,20000):
        p = 1 << (m.bit_length()-1)
        if 4*p<=3*m:
            t = m-p
            span = t
            assert 4*t >= m
        else:
            t = m//2
            span = m-p//2
            assert 8*span<5*m
        # 4t - 2h <= 3(span+2b+1) forces the reported bound.
        assert 8*(4*t-3*span-3)+64 >= m
        counts["end-strip inequalities"] += 1


def entropy_controls():
    # At a branching site at most one next child may be a
    # directly marked unary site. At all others the next step
    # costs at least a half. Then pay one more forced choice.
    for k in range(2,35):
        assert (Fraction(1,k)+Fraction(k-1,2*k))/2 <= Fraction(3,8)
    for p in range(1,83):
        for j in range(13,32):
            D = 1<<j
            i = D-p
            assert i-1+1+p == D
            for w in (1,2):
                assert 2*(i-w)+2*(p+w)==2*D
            assert 2*(i-1)+p+(p+2)==2*D
            for j0 in range(10,j-1):
                i0 = (1<<j0)-p
                t = D+i0-1
                assert t-i0+1==D
                assert t-(i0+1)+2==D
                assert i+1 < t <= 5*D//4
                counts["secondary unary tests"] += 1
    for b in range(1,36):
        # Finite two-state changes with either terminal type.
        # The two tests concern windows in otherwise bare trees.
        L = 2*(b+4)
        assert L >= 2*(b+3)
        for D in [1<<j for j in range(12,28) if 1<<j > 100*(L+b+2)]:
            assert 5*D//4+1+b < 2*D-(b+1)-L-b-2
            counts["separate entropy windows"] += 1
    # At a later branching position in the general-block version
    # a two-fan can change both shortest costs. An even-only
    # reservoir requires the two changes to be even.
    for _ in range(20000):
        b,L,c = rng.randrange(3,300),rng.randrange(8,200),rng.randrange(1,160)
        gap = rng.randint(c+b+2,c+b+L+1)
        a,d = rng.randrange(b+1),rng.randrange(b+1)
        rich = (a%2 or d%2)
        tweak = 0 if rich else gap%2
        r,s = gap-a-tweak,gap-d+tweak
        assert c<=min(r,s)<=max(r,s)<=c+L+b+4
        assert r+s+a+d==2*gap
        if not rich:
            assert r%2==s%2==0
        counts["late two-fan corrections"] += 1


def exact_steps():
    for a in range(101):
        for c in range(101):
            assert -a+3*c+2*max(0,a-c-1) >= a+c-2
            counts["exact-cell excess inequalities"] += 1
    # Directly check coordinate exclusion on simple words of
    # power arms with actual path gaps at most seven.
    for _ in range(10000):
        r = rng.randrange(1,10)
        marks = sorted(rng.sample(range(7*r),r))
        costs = [1<<rng.randrange(5) for i in marks]
        if any((marks[j]-marks[i]+costs[i]+costs[j]).bit_count()==1
               for i,j in combinations(range(r),2)):
            continue
        R = {i+c for i,c in zip(marks,costs)}
        L = {i-c+64 for i,c in zip(marks,costs)}
        assert len(R|L)==2*r
        counts["exact words passing path test"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions")
    copies()
    coordinate_controls()
    entropy_controls()
    exact_steps()
    for key,n in counts.items():
        print(key,n)
