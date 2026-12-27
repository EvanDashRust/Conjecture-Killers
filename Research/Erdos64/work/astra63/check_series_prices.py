"""Finite charge and coefficient tests for series_prices.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod
from check_series_interfaces import block, cycles, parts

stats = Counter()


def power(p):
    return p >= 2 and not p & (p-1)


def check(E):
    V = {j for e in E for j in e}
    circuits = list(cycles(E))
    if len(circuits) <= 1:
        return
    classes = {}
    for i in range(len(E)):
        key = tuple(idx for idx, c in enumerate(circuits) if i in c)
        classes.setdefault(key, set()).add(i)
    lower, upper, size = [], [], []
    for key, edges in classes.items():
        rest = [e for i, e in enumerate(E) if i not in edges]
        groups = [S for S in parts(V, rest) if len(S)>1]
        a = len(groups)
        b = a+sum(len(parts(S-{x}, rest))>1 for S in groups for x in S)
        assert 1 <= a <= b
        lower.append(a)
        upper.append(b)
        size.append(len(edges))
    used = [tuple(i for i, key in enumerate(classes) if j in key) for j in range(len(circuits))]
    for var in range(3):
        t = tuple(3*size[i] if var == 2 else size[i] + (i+var)%3 for i in range(len(size)))
        excess = [max(0, x-y) for x,y in zip(t,upper)]
        if sum(excess) < 2:
            continue
        old = [sum(t[i] for i in F) for F in used]
        if any(map(power, old)):
            continue
        for extra in range(-1, len(t)):
            choices = [range(a, min(b,t[i])+1+(extra==i))
                       for i,(a,b) in enumerate(zip(lower,upper))]
            denom = prod(map(len,choices))
            direct = Counter()
            hit_any = 0
            for u in product(*choices):
                assert sum(u)<sum(t)
                assert sum(max(0, x-y) for x,y in zip(u,upper)) <= 1
                hit = False
                for j,F in enumerate(used):
                    p = sum(u[i] for i in F)
                    if power(p):
                        assert old[j]==p+sum(t[i]-u[i] for i in F)
                        direct[j]+=1
                        stats["digon" if p==2 else "dyadic"]+=1
                        hit = True
                hit_any += hit
                stats['vectors']+=1
            mean = bound = Fraction()
            for j,F in enumerate(used):
                c = Counter({0:1})
                for i in F:
                    w = Counter()
                    for p,r in c.items():
                        for v in choices[i]:
                            w[p+v]+=r
                    c = w
                possible = [p for p in c if power(p)]
                avg = Fraction(sum(c[p] for p in possible),sum(c.values()))
                assert avg==Fraction(direct[j],denom)
                mean += avg
                bound += min(1, Fraction(len(possible),max(len(choices[i]) for i in F)))
            assert Fraction(hit_any,denom)<=mean<=bound
            # Small bare graphs below are on at most six branch sites.
            # Here we also check coverage directly, not just its area.
            assert hit_any==denom
            stats["boxes"]+=1
            stats["boxes_using_remote_splits"]+=lower!=upper
            if sum(excess)==2:
                stats["two_extra_units"]+=1


if __name__=="__main__":
    for n in range(4,6):
        V=set(range(n))
        U=list(combinations(range(n),2))
        for m in range(n+1,len(U)+1):
            for E in combinations(U,m):
                if block(V,E):
                    check(E)
    # Two triangles sharing a vertex and one external bridge path.
    check([(0,1),(0,2),(1,2),(0,3),(0,4),(3,4),(2,5),(5,4)])
    for k,v in sorted(stats.items()):
        print(k,v)
