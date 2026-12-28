"""Exact short-menu and random-cut calculations for JointCuts.md."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

ALPHABET = (-2, -1, 1, 2)


def sign(z):
    return (z > 0) - (z < 0)


@lru_cache(None)
def distribution(k):
    return Counter(sum(w) for w in product(ALPHABET, repeat=k))


def signed_count(a, k):
    return sum(sign(a-r)*n for r,n in distribution(k).items())


def gain(d, t):
    # The initial t pairs of neighbors are adjacent within N(v).
    value = count = 0
    for w in product(ALPHABET, repeat=d+1):
        center, *xs = w
        m = signed_count(2*center-sum(xs), 4-d)
        for side in (1, -1):
            # Coefficients count by number of crossing neighbor edges.
            poly = [4**(4-d)+side*m]
            for i,x in enumerate(xs):
                k = 3-int(i < 2*t)
                other = xs[i^1] if i < 2*t else 0
                eta = signed_count(2*x-center-other, k)
                poly = [a*(4**k+side*eta)+b*(4**k-side*eta)
                        for a,b in zip(poly+[0],[0]+poly)]
            count += sum(poly)
            value += sum(a*min(2,max(0,k-1)) for k,a in enumerate(poly))
    assert count == 4**(5+3*d-2*t)*2**(1+d)
    return Fraction(value,count)


def correction():
    # Minus the expected product of signs on a triangle-free edge.
    a = 0
    for x,y in product(ALPHABET,repeat=2):
        m = signed_count(2*x-y,3)
        n = signed_count(2*y-x,3)
        a += m*n
    return Fraction(-a,4**8)


def hyperforest_test():
    # Check the triangle and selected-overlap forest and simple quotient
    # assertions on all admissible graphs on five labeled vertices.
    edges = list(combinations(range(5),2))
    def pair(x,y):
        return tuple(sorted((x,y)))
    cycles = set()
    from itertools import permutations
    for k in range(3,6):
        for path in permutations(range(5),k):
            cycles.add(frozenset(pair(x,y) for x,y in zip(path,path[1:]+path[:1])))
    tests = 0
    for n in range(len(edges)+1):
        for selected in combinations(edges,n):
            e = set(selected)
            circuit = [c for c in cycles if c<=e]
            tri = [c for c in circuit if len(c)==3]
            if any(len(c)==4 for c in circuit):
                continue
            tri_edges = set().union(*tri)
            available = e-tri_edges
            for m in range(len(available)+1):
                for chosen in combinations(available,m):
                    overlap = set(chosen)
                    if any(any(k<=len(c)+len(overlap&c) and len(c)<=k
                               for k in (4,8)) for c in circuit):
                        continue
                    tests += 1
                    block_edges = overlap|tri_edges
                    component = list(range(5))
                    for a,b in block_edges:
                        u,v = component[a],component[b]
                        component = [u if x==v else x for x in component]
                    assert len(set(component))==5-2*len(tri)-m
                    remaining = [pair(component[x],component[y]) for x,y in e-block_edges]
                    assert all(x!=y for x,y in remaining)
                    assert len(set(remaining))==len(remaining)
    print("Admissible five-vertex triangle and overlap tests",tests)


if __name__ == "__main__":
    hyperforest_test()
    gamma = correction()
    assert gamma==Fraction(11025,32768)
    print("Overlap correction",gamma)
    print("d t exact expected gain and local correction")
    for d in range(5):
        for t in range(d//2+1):
            g = gain(d,t)
            c = d-1-2*g
            assert c<=Fraction(-1,100)+Fraction(2,25)*(4-d)+2*gamma*t/3
            print(d,t,g,c)
