"""Graph-specific half weight checks over the binary field, Python 3."""
from itertools import combinations, permutations
from collections import Counter
from random import Random

rng = Random(642112)
C = Counter()


def gf_rank(rows):
    basis = {}
    for x in rows:
        while x and x.bit_length() in basis:
            x ^= basis[x.bit_length()]
        if x:
            basis[x.bit_length()] = x
    return len(basis)


def prod(A, B):
    y = 0
    while A:
        y ^= B << ((A & -A).bit_length()-1)
        A &= A-1
    return y


def forest(n, edges, s):
    rep = list(range(n))
    for i,(a,b) in enumerate(edges):
        if s>>i&1:
            a, b = rep[a], rep[b]
            if a==b:
                return False
            rep = [b if t==a else t for t in rep]
    return True


def det_test(n,E):
    # Give y_i the value v^(2 j_i) and use actual permutations.
    J = [rng.randrange(0, 7) for _ in E]
    M = [[int(i==j) for i in range(n)] for j in range(n)]
    for (a,b),j in zip(E,J):
        for p in (a,b):
            for q in (a,b):
                M[p][q] ^= 1 << (2*j)
        M[a][b] ^= 1 << j
        M[b][a] ^= 1 << j
    det = 0
    for perm in permutations(range(n)):
        v = 1
        for i,j in enumerate(perm):
            v = prod(v,M[i][j])
        det ^= v
    expected = 0
    for s in range(1<<len(E)):
        if forest(n,E,s):
            expected ^= 1 << (2*sum(b for j,b in enumerate(J) if s>>j & 1))
    assert det == expected
    C['permutation determinants'] += 1



def even(n,E):
    words = []
    for s in range(1<<len(E)):
        ends = 0
        for i,(a,b) in enumerate(E):
            if s>>i & 1:
                ends ^= (1<<a) ^ (1<<b)
        if ends == 0:
            words.append(s)
    return words


def order(P):
    if P == 0:
        return 10**9
    a = 0
    while P.bit_count()%2 == 0:
        q = 0
        while P:
            j = P.bit_length()-2
            q ^= 1<<j
            P ^= 3<<j
        a += 1
        P = q
    return a


def test(n,E,small):
    W = even(n,E)
    B = []
    for x in W:
        if gf_rank(B+[x]) > len(B):
            B.append(x)
    r = len(B)
    assert 1<<r == len(W)
    for s in (range(1<<(n-1)) if small else (rng.randrange(1<<n) for _ in range(22))):
        cut = sum(1<<i for i,(a,b) in enumerate(E) if (s>>a ^ s>>b)&1)
        rho = gf_rank([sum(((x&y&cut).bit_count()%2)<<j for j,y in enumerate(B)) for x in B])
        assert rho%2 == 0
        for k in range(2):
            vals = [((cut>>i)&1)+2*(rng.randrange(-4,5) if k else 0) for i in range(len(E))]
            P = 0
            for x in W:
                d = sum(v for i,v in enumerate(vals) if x>>i&1)
                assert d%2 == 0
                P ^= 1 << (d//2 + 4*len(E))
            a = order(P)
            assert a >= r-rho//2
            C['signed valuation tests' if k else 'cut-only tests'] += 1
            if a == r-rho//2 < r:
                C['sharp nonzero loss'] += 1

for n in range(1,6):
    K = list(combinations(range(n),2))
    for m in range(1<<len(K)):
        edges = [e for i,e in enumerate(K) if m>>i&1]
        test(n,edges,True)
        det_test(n,edges)
        C['simple graphs through five'] += 1
for n in range(2,9):
    K = list(combinations(range(n),2))
    for _ in range(32):
        edges = rng.choices(K,k=rng.randint(n, min(n+4,10)))
        test(n,edges,False)
        if n<=6:
            det_test(n,edges)
        C['multigraph trials'] += 1
assert C['sharp nonzero loss'] > 0
for k in sorted(C):
    print(k,C[k])
