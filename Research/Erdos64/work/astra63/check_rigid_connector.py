"""Finite controls for the rigid connector budget. Python 3.10+, assertions on.

Enumerate small graphs for the structural decomposition. Use synthetic
two-poles for simultaneous layouts, not candidate dyadic-free minima.
"""
from collections import Counter
from itertools import combinations, product

assert __debug__
stats = Counter()


def subsets(V):
    V = tuple(sorted(V))
    for i in range(len(V)+1):
        for S in combinations(V, i):
            yield set(S)


def ext(g, V):
    return set().union(*(g[x] for x in V))-V


def connected(g, V):
    if not V:
        return False
    reached = {min(V)}
    while (more := ext(g, reached) & V):
        reached.update(more)
    return reached == V


def kconn(g, V, k):
    return len(V) > k and all(connected(g, V-set(S))
                              for j in range(k) for S in combinations(V, j))


def edge(g, x, y):
    assert x != y and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def from_edges(n, E):
    g = [set() for _ in range(n)]
    for x, y in E:
        edge(g, x, y)
    return g


def paths(g, s, t):
    stack = [(s,)]
    while stack:
        q = stack.pop()
        if q[-1] == t:
            yield q
        else:
            for v in g[q[-1]] - set(q):
                stack.append(q+(v,))


def cycles(g):
    for root in range(len(g)):
        stack = [(root,)]
        while stack:
            w = stack.pop()
            for v in g[w[-1]]:
                if v == root and len(w) >= 3 and w[1] < w[-1]:
                    yield w
                if v > root and v not in w:
                    stack.append(w+(v,))


def check_decomposition():
    # Terminals are fixed at 0 and 1. Minimum-degree and avoidance tests
    # are unnecessary for the two-vertex separator calculation.
    for n in range(4, 7):
        V = set(range(n))
        I = V - {0, 1}
        for E in subsets(set(combinations(V, 2)) - {(0, 1)}):
            g = from_edges(n, E)
            if len(g[0]) != 2 or len(g[1]) != 2:
                continue
            if not connected(g, I) or not kconn(g, V, 2):
                continue
            parts = [S for S in subsets(I) if S and S != I and len(ext(g, S)) == 2]
            cuts = [S for S in parts if not any(S < T for T in parts)]
            U = V - set().union(*cuts)
            H = [a & U for a in g]
            prices = {e: {1} for e in E if set(e) <= U}
            for S in cuts:
                for T in cuts:
                    if T != S:
                        assert not (S | ext(g, S)) & T
                        assert ext(g, S) != ext(g, T)
                x, y = sorted(ext(g, S))
                assert {x, y} != {0, 1} and {x, y} <= U
                if x not in H[y]:
                    edge(H, x, y)
                J = S | {x, y}
                slot = [a & J for a in g]
                prices[x,y] = {len(p)-1 for p in paths(slot, x, y)}
                if x not in slot[y]:
                    edge(slot, x, y)
                assert kconn(slot, J, 2)
                stats['slots'] += 1
            assert len(H[0]) == len(H[1]) == 2
            assert {len(p)-1 for p in paths(g, 0, 1)} == set().union(
                *(sums(p, prices, False) for p in paths(H, 0, 1)))
            edge(H, 0, 1)
            assert kconn(H, U, 3)
            stats['two-connected cases'] += 1


def sums(p, prices, close):
    q = tuple(p) + ((p[0],) if close else ())
    S = {0}
    for x, y in zip(q, q[1:]):
        S = {a+b for a in S for b in prices[min(x,y), max(x,y)]}
    return S


def expansion(base, assignment):
    # Every constituent is the diamond with two bivalent ports.
    g = [set() for _ in base]
    charges = {}
    def fresh():
        g.append(set())
        return len(g)-1

    for u in range(len(base)):
        for v in sorted(base[u]):
            if u >= v:
                continue
            joins = assignment.get((u,v))
            if not joins:
                edge(g,u,v)
                charges[u,v] = {1}
                continue
            k = len(joins)-1
            assert k >= 1
            last = u
            for j in range(k):
                x = last
                if joins[j]:
                    x = fresh()
                    edge(g,last,x)
                y = v if j == k-1 and not joins[-1] else fresh()
                r, s = fresh(), fresh()
                for a,b in [(x,r),(x,s),(r,s),(r,y),(s,y)]:
                    edge(g,a,b)
                last = y
            if joins[-1]:
                edge(g,last,v)
            charges[u,v] = set(range(2*k+sum(joins), 3*k+sum(joins)+1))
    return g, charges


def check_layouts():
    base = from_edges(4, set(combinations(range(4),2))-{(0,1)})
    saved = {}
    # Some tests deliberately activate a terminal or put two changes at a hub.
    for w, y, z in product(product(range(2),repeat=3),
                           product(range(2),repeat=2),product(range(2),repeat=2)):
        a = {(2,3): w, (0,2): y, (1,3): z}
        g, prices = expansion(base, a)
        count = sum(map(sum,a.values()))
        assert len(g) == 4+4*4-7+count
        assert sum(map(len,g)) == 2*(2+4*5+count)
        for i in range(4):
            extra = sum(1-J[0 if i==x else -1] for (x,t),J in a.items() if i in (x,t))
            assert len(g[i]) == len(base[i])+extra
        assert min(map(len,g[4:])) >= 3
        spec = {len(p)-1 for p in paths(g,0,1)}
        assert spec == set().union(*(sums(p,prices,False) for p in paths(base,0,1)))
        cls = {len(c) for c in cycles(g)}
        assert cls == {3,4}.union(*(sums(c,prices,True) for c in cycles(base)))
        key = tuple(map(sum,(w,y,z)))
        assert saved.setdefault(key,(spec,cls)) == (spec,cls)
        stats['layout assignments'] += 1
    stats['connector totals'] = len(saved)


def check_hall():
    # Verify the residual request rule against every orientation of singular
    # bonuses, on all simple graphs through order four.
    V = set(range(4))
    for E in subsets(set(combinations(V, 2))):
        feasible = set()
        for choices in product(*E):
            got = Counter(choices)
            for req in product(*(range(got[v]+1) for v in range(4))):
                feasible.add(req)
        caps = [(U, sum(bool(set(e)&U) for e in E)) for U in subsets(V)]
        for req in product(range(4), repeat=4):
            ok = all(sum(req[v] for v in U) <= cap for U,cap in caps)
            assert ok == (req in feasible)
            stats['Hall tests'] += 1


if __name__ == '__main__':
    check_decomposition()
    check_layouts()
    check_hall()
    for k,v in sorted(stats.items()):
        print(k,v)
    print('PASS: structural, layout and orientation identities only')
