"""Finite checks of the stretch and short differing-arc arguments.

The sampled graphs do not have to pass any minimum test. Only local
comparisons and the geometry of a proposed shortcut are checked.
"""
import itertools as it
import random


def paths(adj, s, t, forbidden=frozenset()):
    def visit(P):
        if P[-1] == t:
            yield tuple(P)
            return
        for v in sorted(adj[P[-1]]):
            if v not in P and v not in forbidden:
                yield from visit(P + [v])
    yield from visit([s])


def arcs(P, Q):
    a = 0
    while P[a+1] == Q[a+1]:
        a += 1
    b = 0
    while P[-2-b] == Q[-2-b]:
        b += 1
    n1, n2 = len(P)-1-b, len(Q)-1-b
    if set(P[a+1:n1]) & set(Q[a+1:n2]):
        return None
    return P[:a+1], P[a:n1+1], Q[a:n2+1], P[n1:]


def trial():
    rng = random.Random(632)
    tests = pairs = inner = tails = 0
    for _ in range(600):
        n = rng.randrange(5, 13)
        G = [set() for _ in range(n)]
        for i in range(1, n):
            G[i].add(i-1)
            G[i-1].add(i)
        for i in range(rng.randrange(1, 8)):
            a,b = rng.sample(range(n), 2)
            G[a].add(b)
            G[b].add(a)
        choices = list(paths(G, 0, n-1))
        if len(choices) < 2:
            continue
        colors = {P:rng.randrange(2) for P in choices}
        colors[choices[0]] = 0
        colors[choices[-1]] = 1
        pairs += len(choices)
        possible = []
        for P,Q in it.combinations(choices, 2):
            if colors[P] == colors[Q]:
                continue
            cut = arcs(P,Q)
            if cut is not None:
                A,R,S,B = cut
                possible.append((len(A)+len(B)-2, len(R)+len(S)-2, cut))
        assert possible
        for den, num in [(200,201), (11,12), (2,3), (1,5)]:
            _, _, (A,R,S,B) = min(possible, key=lambda x:den*x[0]+num*x[1])
            C = R[:-1] + S[:0:-1]
            U = set(C) | set(A) | set(B)
            assert len(C) == len(set(C))
            for v in C:
                for w in C:
                    if v >= w:
                        continue
                    i = abs(C.index(v)-C.index(w))
                    length = min(i,len(C)-i)
                    for J in paths(G, v, w, U-{v,w}):
                        assert num*(len(J)-1) >= (num-den)*length
                        inner += 1
            for front, rear, r, s in [(A,B,R,S),(B[::-1],A[::-1],R[::-1],S[::-1])]:
                backwards = front[0] != 0
                def tint(P):
                    return colors[P[::-1] if backwards else P]
                for side, opp in [(r,s),(s,r)]:
                    X = front + side[1:] + rear[1:]
                    Y = front + opp[1:] + rear[1:]
                    assert tint(X) != tint(Y)
                    for i,x in enumerate(front[:-1]):
                        h = len(front)-1-i
                        for u,y in enumerate(side):
                            for J in paths(G, x, y, U-{x,y}):
                                j = len(J)-1
                                L = front[:i]+J+side[u+1:]+rear[1:]
                                assert len(set(L)) == len(L)
                                if tint(L) != tint(X):
                                    decrease = num*(len(opp)-1-j)+(num-den)*(len(side)-1-u-h)
                                    assert decrease <= 0
                                else:
                                    assert num*(u-j) <= (num-den)*h
                                if u < len(side)-1:
                                    M = front[:i]+J+side[:u][::-1]+opp[1:]+rear[1:]
                                    assert len(set(M)) == len(M)
                                    if tint(L) != tint(M):
                                        assert h <= j
                                    if tint(M) != tint(Y):
                                        assert num*(len(side)-1-u-j) <= (num-den)*h
                                tails += 1
            tests += 1
    print("terminal paths and optimizations", pairs, tests)
    print("interior and tail comparisons", inner, tails)


def charge():
    steps = 0
    for m in range(33, 501):
        for x in range(17, m//2+1):
            y = m-x
            r = (x-1)//16
            assert r > 0 and r < x
            assert max(x+r,y+r) < m
            assert 2*(m*m-(x+r)**2-(y+r)**2) >= x*m
            assert m+2*r == (x+r)+(y+r)
            steps += 1
    print("split potentials", steps)


if __name__ == "__main__":
    assert __debug__
    trial()
    charge()
