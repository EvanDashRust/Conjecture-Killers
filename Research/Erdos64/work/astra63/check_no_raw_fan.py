"""Independent finite checks for the two-lead fan arithmetic obstruction.

Uses intervals as exact integer sets. The metric test enumerates trees
via Pruefer words and uses actual graph distances.
"""
from itertools import combinations, combinations_with_replacement, product
from heapq import heapify, heappop, heappush
from collections import deque


def dyadic(low):
    return 1 << (max(low, 4)-1).bit_length()


def union(pieces):
    out = []
    for u, v in sorted(pieces):
        assert 0 < u <= v
        if out and out[-1][1] + 1 >= u:
            out[-1] = (out[-1][0], max(out[-1][1], v))
        else:
            out.append((u, v))
    return out


def sumset(A, B):
    return union((a + c, b + d) for a, b in A for c, d in B)


def hit(A, t):
    return any(dyadic(a + t) <= b + t for a, b in A)


def menus(n, B):
    assert B >= n + 4
    Z = 16*(B+n+2)
    R = dyadic(4096*(n+1)*Z)
    Q = R
    m = {i: [(R, 11*R//8), (2*R, 19*R//8)] for i in range(1, n+1)}
    for c in range(5):
        Q *= 32
        for i in m:
            if i % 5 == c:
                m[i].append((Q-3, Q))
    K = 4
    while K <= n + 4:
        for c in range(5):
            Q *= 32
            for i in m:
                if (i//K) % 5 == c:
                    m[i].append((Q-min(2*K-1, B), Q-K))
        K *= 2
    if K <= B:
        Q *= 32
        for i in m:
            m[i].append((Q-B, Q-K))
    Q *= 32
    for i in m:
        a, b = 3*Q//8 + i*Z + i, 5*Q//8 - i*Z - i
        m[i].extend([(a, a), (b-B-n, b+n)])
    cells = [list(m)]
    while cells:
        Q *= 32
        new_cells = []
        for c, sites in enumerate(cells, 1):
            mid = len(sites)//2
            x, y = sites[:mid], sites[mid:]
            for i in x:
                a = 3*Q//8 + c*Z + i
                m[i].append((a, a))
            for j in y:
                b = 5*Q//8 - c*Z - j
                m[j].extend([(b-B-n, b-5), (b-3, b+n)])
            new_cells.extend(z for z in (x,y) if len(z) >= 2)
        cells = new_cells
    S = dyadic(n**4*Q)
    return [union(A + [(S,2*S-4*Q)]) for A in m.values()]


def check_menu(n, B):
    sets = menus(n, B)
    tests = 0
    for A in sets:
        assert all(b < 2*a + 1 for a,b in A)
        assert all(hit(A,t) for t in range(B+1))
        assert 2*A[0][0] + 3 <= A[-1][1]
        tests += B + 1
    for i,j in combinations_with_replacement(range(n), 2):
        sums = sumset(sets[i], sets[j])
        for t in range(B + 1):
            assert hit(sums, t) == (i == j or t != abs(i-j) + 4), (i,j,t)
            tests += 1
    low_aux = sets[0][:2]
    sums = sumset(low_aux, low_aux)
    for k in range(3, 80):
        sums = sumset(sums, low_aux)
        assert len(sums) == 1 and all(hit(sums,t) for t in range(B+1))
        tests += B + 1
    print("fan", n, "offsets", B, "maximum bits", sets[0][-1][1].bit_length(), "tests", tests)


def tree_distances(word):
    n = len(word) + 2
    adj = [[] for _ in range(n)]
    deg = [1+word.count(i) for i in range(n)]
    leaves = [i for i in range(n) if deg[i] == 1]
    heapify(leaves)

    def link(i,j):
        adj[i].append(j)
        adj[j].append(i)
    for i in word:
        link(i, heappop(leaves))
        deg[i] -= 1
        if deg[i] == 1:
            heappush(leaves,i)
    link(*leaves)
    d = [[-1]*n for _ in range(n)]
    for source in range(n):
        d[source][source] = 0
        pending = deque([source])
        while pending:
            i = pending.popleft()
            for j in adj[i]:
                if d[source][j] < 0:
                    d[source][j] = d[source][i] + 1
                    pending.append(j)
    return d


def check_metric():
    # Vertex zero is the chosen extreme and vertices 1..4 are the
    # alternatives. Keep all profiles from trees with up to two extra
    # vertices. Add repeated-contact profiles by reusing labels.
    labels = list(combinations(range(1,5),2))
    profiles = set()
    for n in range(3,8):
        for word in product(range(n), repeat=n-2):
            d = tree_distances(word)
            contacts = [list(range(5))] if n >= 5 else product(range(n), repeat=5)
            for contact in contacts:
                x = contact[0]
                def limb(i,j):
                    u,v = contact[i],contact[j]
                    return d[x][u] + d[x][v] - d[u][v]
                p = tuple(limb(i,j) for i,j in labels)
                assert min(p) == min(p[:3])
                profiles.add(tuple(i for i,t in enumerate(p) if t == min(p)))
    for a,b in product(profiles, repeat=2):
        assert set(a).intersection(b)
    print("minimum limb profiles", len(profiles), "simultaneous tests", len(profiles)**2)


if __name__ == "__main__":
    for args in [(3,7),(4,8),(5,40),(8,64),(13,17),(16,64),(21,80)]:
        check_menu(*args)
    check_metric()
