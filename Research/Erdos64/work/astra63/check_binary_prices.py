"""Binary price controls, Python 3.10+, no external packages."""
from itertools import combinations, combinations_with_replacement, product
from math import comb


def heights(A):
    if not A:
        return set()
    if not max(A):
        return {0}
    E = heights({x//2 for x in A if not x % 2})
    O = heights({x//2 for x in A if x % 2})
    return {2*h for h in E | O} | {2*h+1 for h in E & O}


def pivots(L, U):
    return {D: max(k for k in range(U-L+1) if not k & D and k & (D-L) == D-L)
            for D in [1 << j for j in range(U.bit_length())] if L <= D <= U}


def submasks(x):
    s = x
    while True:
        yield s
        if not s:
            break
        s = (s-1) & x


def sumsets(A, B):
    return {x+y for x in A for y in B}


def tot(A):
    S = {0}
    for X in A:
        S = sumsets(S, X)
    return S


def gaussian(A):
    R = {}
    for x in sorted(A):
        v = sum((comb(x, j) % 2) << j for j in range(x+1))
        while v:
            i = (v & -v).bit_length()-1
            if i not in R:
                R[i] = v
                break
            v ^= R[i]
    return set(R)


def direct():
    count = 0
    for k in range(14):
        for S in combinations(range(13), k):
            H = heights(S)
            assert H == gaussian(S)
            assert all(j in H for x in H for j in submasks(x))
            count += 1
    print('price sets, recursion against Gaussian elimination', count)
    count = 0
    for U in range(3, 133):
        for L in range(3, U+1):
            missing = set(range(U-L+1))-heights([x for x in range(L, U+1) if x & (x-1)])
            M = pivots(L, U)
            assert set(M.values()) == missing and len(M) == len(missing)
            for D, h in M.items():
                for j in range(h, U-L+1):
                    assert (comb(j, D-L)+comb(j, 2*D-L)) % 2 == (j == h)
            count += 1
    print('intervals and last nonzero coefficient checks', count)
    assert pivots(3, 8) == {4: 3, 8: 5} and heights({3, 8}) == {0, 1}


def carry():
    tests = 0
    for q in range(1, 5):
        for terms in combinations_with_replacement(range(16), q):
            reachable = tot([set(submasks(x)) for x in terms])
            for target in range(32):
                ok = all(sum(x % (1 << j) for x in terms) >= target % (1 << j)
                         for j in range(1, target.bit_length()+1))
                assert ok == (target in reachable)
                tests += 1
    print('carry decisions', tests)


def ring():
    G = [set() for _ in range(8)]

    def link(x, y, length):
        for _ in range(length-1):
            z = len(G)
            G.append({x})
            G[x].add(z)
            x = z
        assert x != y and y not in G[x]
        G[x].add(y)
        G[y].add(x)

    A = []
    for i, (s, d) in enumerate(zip([2, 1, 1, 1], [2, 3, 8, 8])):
        link(2*i, 2*i+1, s)
        link(2*i, 2*i+1, s+d)
        link(2*i+1, (2*i+2) % 8, 2)
        A.append({s, s+d})

    def lengths(P):
        if len(P) >= 3 and P[0] in G[P[-1]] and P[1] < P[-1]:
            yield len(P)
        for z in G[P[-1]]:
            if z > P[0] and z not in P:
                yield from lengths(P+[z])

    actual = sorted(l for i in range(len(G)) for l in lengths([i]))
    expected = [sum(T)+8 for T in product(*A)]+[sum(T) for T in A]
    assert actual == sorted(expected)
    assert pivots(13, 34) == {16: 15, 32: 19}
    assert set(pivots(13, 34).values()) & tot([heights(X) for X in A]) == {19}
    assert 32 in actual
    print('physical cycle lengths with multiplicities', actual)
    for k in range(4, 15):
        p = 1 << k
        diff = [3 << i for i in range(k-1)]+[p//2]
        sets = [{int(i == 1)+1, int(i == 1)+1+d} for i, d in enumerate(diff)]
        prices = tot(sets+[{k}])
        assert tot([heights(X) for X in sets]) == set(range(p))
        assert {v % p for v in prices} == set(range(p))
        assert len({v % 3 for v in prices}) == 2
        assert p in prices or 2*p in prices
        assert all(sum(X) & (sum(X)-1) for X in sets)
    print('gapped rings checked, k = 4 through 14')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    direct()
    carry()
    ring()
