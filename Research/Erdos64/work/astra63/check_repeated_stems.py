"""Finite controls for RepeatedStemDensity.md and RepeatedStemBarrier.md.

The large Haight--Ruzsa basis is an existence input, not generated here.
The physical controls independently evaluate the lengths of bounded local
cell paths. No exhaustive search of all constrained physical arms is claimed.
"""
from itertools import product
from random import Random


def rotate(mask, i, m):
    return ((mask << i) | (mask >> (m-i))) & ((1 << m)-1)


def positions(mask):
    while mask:
        least = mask & -mask
        yield least.bit_length()-1
        mask -= least


def sumset(A, B, m):
    answer = 0
    for i in positions(A):
        answer |= rotate(B, i, m)
    return answer


def cyclic():
    tested = controls = 0
    for m in range(1, 12):
        powers = {pow(2, i, m) for i in range(20, 20+2*m+1)}
        # Translation of one set determines the translation of the doubled sum,
        # so explicitly use all A,B, not only normalized representatives.
        doubles = [sumset(a, a, m) for a in range(1 << m)]
        for a in range(1, 1 << m):
            for b in range(a, 1 << m):
                if 2*(a.bit_count()+b.bit_count()) <= m:
                    continue
                s = sumset(doubles[a], doubles[b], m)
                if any((s >> p) & 1 for p in powers):
                    tested += 1
                    continue
                assert m % 3 == 0
                assert len({k % 3 for k in positions(a)}) == 1
                assert len({k % 3 for k in positions(b)}) == 1
                controls += 1
    return tested, controls


def route_test():
    # Actual graph with smaller parameters for testing the access identity.
    counts = 0
    for a, h, T in product((7, 8, 10, 11), (3, 4, 5), (1, 2, 3)):
        graph = {}

        def edge(v, w):
            graph.setdefault(v, set()).add(w)
            graph.setdefault(w, set()).add(v)

        def path(u, v, tag, length, changes):
            nodes = [u]+[(tag,j) for j in range(length-1)]+[v]
            for j, (x, y) in enumerate(zip(nodes, nodes[1:])):
                edge(x, y)
                if j < changes:
                    z = ("alt", tag, j)
                    edge(x, z)
                    edge(z, y)

        path("u","x","left",a-2,T)
        path("v","x","right",a-2,T)
        path("u","v","short",h,0)
        path("u","v","shorter",h+1,0)
        edge("x","base")
        edge("u","Y")
        edge("v","Z")

        def menu(u, v):
            seen = {u}
            lengths = set()

            def walk(x):
                if x == v:
                    lengths.add(len(seen)-1)
                    return
                for y in graph[x]-seen:
                    seen.add(y)
                    walk(y)
                    seen.remove(y)
            walk(u)
            return lengths

        expected = set(range(a, a+T+1)) | set(range(a+h, a+h+T+2))
        assert menu("base", "Y") == menu("base", "Z") == expected
        assert menu("Y","Z") == {h+2,h+3} | set(range(2*a-2,2*a-1+2*T))
        counts += 1
    return counts


def barrier_bounds(rng):
    tests = 0
    for _ in range(10000):
        m = rng.randrange(10001, 10**17)
        Q = 1 << ((1024*m).bit_length()+rng.randrange(15))
        W = Q//(2*m)
        T = 1 << ((W//32).bit_length()-1)
        h = 6*T
        assert T >= 4
        assert 14*T+2+h+3 <= W
        assert 8*T < 2*h+4 <= 2*h+6 < 16*T
        assert 5*6*(16*Q+2*m) < Q*10000
        tests += 1
    return tests


if __name__ == "__main__":
    assert __debug__
    print("cyclic positive cases, modulo-three exceptions", cyclic())
    print("physical arm menu instances", route_test())
    print("thickening and price bounds", barrier_bounds(Random(29417)))
