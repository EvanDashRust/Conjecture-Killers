"""Exhaust the exchange inequalities and short-collar witnesses.

The synthetic ears are simple paths. The test only needs the length and
disjointness properties, not the dyadic or comparison hypotheses.
"""
from itertools import combinations,product


def intervals():
    collars = repeated = threes = 0
    for w in range(8,45):
        for l in range(1,w+1):
            for y in range(l+1):
                for b in range(1,min(y,l-y)):
                    # Every mark can be retained on its side.
                    assert b+max(y,l-y) < l
                    collars += 1
                for z in range(l+1):
                    if z==y:
                        continue
                    cost = w//4
                    alt = cost if y in (0,l) else 2*cost
                    if alt < l:
                        continue
                    tail = range(z+1) if z<y else range(z,l+1)
                    assert y not in tail and cost+len(tail)-1 <= w
                    repeated += 1
            for a,b,c in combinations(range(l+1),3):
                cost = w//4
                if 2*a<=l<=2*c:
                    assert cost+a<=w and cost+(l-c)<=w and a<c
                else:
                    if 2*a>l:
                        a,b,c=l-c,l-b,l-a
                    assert cost+a <= w and 2*cost+c-b <= w
                    assert a < b < c < l
                threes += 1
    return collars,repeated,threes


def arms():
    count = 0
    for l in range(2,22):
        w = 4*l+3
        for y,z in product(range(l+1),repeat=2):
            if y==z:
                continue
            for c in range(1,w//4+1):
                def arm(i,a):
                    return [('new',i)] + [(i,j) for j in range(c-1)] + [('ear',a)]
                replacement = arm('a',y)
                if y not in (0,l):
                    replacement += arm('b',y)[-2::-1]
                if len(replacement)-1 < l:
                    continue
                second = arm('c',z)
                tail = range(z-1,-1,-1) if z<y else range(z+1,l+1)
                second.extend(('ear',j) for j in tail)

                assert len(set(second))==len(second)
                assert len(set(replacement))==len(replacement)
                assert not set(second).intersection(replacement)
                assert max(len(second),len(replacement))<=w+1
                count += 1
    return count


if __name__ == "__main__":
    print("collars, repeated costs, triples",intervals())
    print("disjoint two-ear exchanges",arms())
