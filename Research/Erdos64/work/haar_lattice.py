"""Explore witnesses for dyadic cycles in three-shift abelian Haar graphs."""
from functools import cache
from itertools import combinations
from math import gcd

SHIFTS = ((0, 0), (1, 0), (0, 1))

def egcd(a, b):
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, k, l = egcd(b, a % b)
    return g, l, k - (a // b) * l

def hnf(vectors):
    vectors = [v for v in vectors if v != (0,0)]
    if not vectors:
        return ()
    index = gcd(*(x*b-y*a for (x,y),(a,b) in combinations(vectors, 2)))
    if index == 0:
        x,y = vectors[0]
        g = gcd(x,y)
        x,y = x//g,y//g
        if x < 0 or (x == 0 and y < 0):
            x,y = -x,-y
        factor = gcd(*(a//x if x else b//y for a,b in vectors))
        return ((x*factor,y*factor),)
    ht, xt = 0, 0
    for x,y in vectors:
        ht, u, v = egcd(ht, y)
        xt = xt*u + x*v
    width = index // ht
    return ((width,0),(xt%width,ht))

def canonical(lattice,p):
    x,y = p
    if len(lattice) == 1:
        a,b = lattice[0]
        k = x//a if a else y//b
        return x-k*a, y-k*b
    if len(lattice) == 2:
        (width,_),(skew,ht) = lattice
        return (x-(y//ht)*skew)%width, y%ht
    return p

def children(lattice, path):
    sublattices = set()
    for color in (0, 1):
        for (x,y),(a,b) in combinations(path[color::2], 2):
            new = hnf(lattice + ((x-a,y-b),))
            assert new != lattice
            if len(set(canonical(new, s) for s in SHIFTS)) == 3:
                sublattices.add(new)
    return sublattices

def witness(lattice):
    canon = lambda p: canonical(lattice,p)
    start = (0,0)
    best = None
    for target in (4,8,16):
        path, colors, steps = [start], [{start}, set()], []
        def visit(x,y):
            nonlocal best
            num = len(steps)
            color = (num+1)%2
            sign = 1 if color else -1
            for i,(a,b) in enumerate(SHIFTS):
                if steps and steps[-1] == i:
                    continue
                q = x+sign*a,y+sign*b
                cq = canon(q)
                if num+1 == target:
                    if cq == start:
                        ch = children(lattice, path)
                        if best is None or len(ch)<len(best[1]):
                            best = tuple(steps+[i]),ch
                    continue
                if cq in colors[color]:
                    continue
                colors[color].add(cq)
                path.append(q)
                steps.append(i)
                visit(*q)
                steps.pop()
                path.pop()
                colors[color].remove(cq)
        visit(*start)
        if best is not None:
            break
    return best

@cache
def certify(lattice):
    result = witness(lattice)
    if result is None:
        print("UNRESOLVED:", lattice, flush=True)
        return False
    word, subs = result
    print(lattice, ''.join(map(str,word)), len(subs), flush=True)
    status = [certify(s) for s in sorted(subs)]
    return all(status)

if __name__ == "__main__":
    print("success?",certify(()),certify.cache_info())
