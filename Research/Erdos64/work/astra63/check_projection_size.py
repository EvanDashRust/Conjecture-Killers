"""Finite arithmetic and path checks for the two explicit deletion notes."""
from fractions import Fraction
from itertools import combinations
from math import gcd
import random


def backwards(a, d):
    assert d >= 0 and a >= d
    return list(range(a, a - d - 1, -1))


def check_walk(path, chords, q, eps):
    assert len(path) == len(set(path)) == 2*q + 1
    assert path[0] % 2 == path[-1] % 2 == eps
    for a, b in zip(path, path[1:]):
        assert abs(a-b) == 1 or (min(a,b) == 0 and max(a,b) in chords)


def chord_paths():
    rng = random.Random(235011)
    nwalk = nsets = 0
    for q in range(2,100):
        for j in range(4):
            # Include a near-minimum-length packing of the odd positions.
            positions = sorted(rng.sample(range(1, 2*(12*q + j*q), 2), 12*q))
            length = positions[-1]
            a = min(i for i in positions if 4*q+2 < i <= length-2*q-2)
            b = min(i for i in positions if a+4*q+2 < i <= length-2*q-2)
            assert (a % 2 == b % 2 == 1)
            for eps in (0,1):
                links = [set() for _ in range(q)]
                def impose(path, delta):
                    check_walk(path, (a,b), q, eps)
                    assert (path[-1]-path[0])//2 == delta
                    assert max(path) <= length
                    u,v = (path[0]//2) % q, (path[-1]//2) % q
                    links[u].add(v)
                    links[v].add(u)
                for c in (a,b):
                    for t in range(q):
                        i = 2*t + eps
                        path = backwards(i,i) + backwards(c,2*q-i-1)
                        impose(path, c//2+1-q)
                        nwalk += 1
                for t in range(q-1):
                    i = 2*t+1-eps
                    path = backwards(a+i,i) + [0] + backwards(b,2*q-2-i)
                    impose(path, (b-a)//2 + 1-q)
                    nwalk += 1
                seen = set()
                stack = [0]
                while stack:
                    v = stack.pop()
                    if v in seen:
                        continue
                    seen.add(v)
                    stack.extend(links[v]-seen)
                assert len(seen) == q
                nsets += 1
    print("Simple parity-preserving layer paths checked", nwalk)
    print("Chord sets forcing all q shifts", nsets)


def pow2(i):
    return i > 0 and (i & (i-1)) == 0


def edge_set(n, mask):
    return [e for i,e in enumerate(combinations(range(n), 2)) if mask >> i & 1]


def has_dyadic(graph):
    # Enumerate undirected simple circuits via DFS, root at minimum.
    def go(s, v, used):
        if s in graph[v] and len(used) >= 3 and pow2(len(used)):
            return True
        return any(go(s, u, used | {u}) for u in graph[v] - used if u > s)
    return any(go(i, i, {i}) for i in range(len(graph)))


def expansion(n, es, d):
    graph = [set() for _ in range(n + (d-1)*len(es))]
    z = n
    for a,b in es:
        p = [a] + list(range(z, z+d-1)) + [b]
        z += d-1
        for i,j in zip(p,p[1:]):
            graph[i].add(j)
            graph[j].add(i)
    return graph


def projection():
    checks = doubles = 0
    for n in range(2,6):
        for mask in range(1 << (n*(n-1)//2)):
            es = edge_set(n,mask)
            old = has_dyadic(expansion(n,es,1))
            for d in (2,4):
                assert has_dyadic(expansion(n,es,d)) == old
                checks += 1
                if es:
                    assert has_dyadic(expansion(n,es+[es[0]],d))
                    doubles += 1
    print("Dyadic equivalences under common exterior price", checks)
    print("Dyadic closure on repeated label pairs", doubles)


def arithmetic():
    for i in range(1,13):
        D = 2**i
        assert (1-Fraction(D-1,D)**(D//2))**2 >= Fraction(1,8)
    for L in range(4,11):
        P = L**2
        D = (10*(P+2)**3)**(P+3)
        C = 10**8*(P+2)**4*D**2
        for b0, k in ((1,0),(0,1)):
            q = 11*D*P*b0 + 2*b0 + 5000*k
            g = 30*b0 + (1+2*P*(P+1))*q
            bridges = g + 30*b0
            assert k+b0+11*D*b0+2*bridges+3*D*g <= C*(b0+k)
        b = C**2
        B, Q, tau = b*b,128*C,Fraction(1,256*C)
        ell = (2*B+1).bit_length()
        assert Fraction(2*(P+1),B)+Fraction(8,Q)+6*tau+Fraction(8*(P+1)*ell,b)<Fraction(1,2*C)
    print("Bernoulli hit probabilities for degree scales 2..4096 and numerical budgets L=4..10 passed")
    print("No global finite census or compact-limit claim checked")


if __name__ == "__main__":
    chord_paths()
    projection()
    arithmetic()
