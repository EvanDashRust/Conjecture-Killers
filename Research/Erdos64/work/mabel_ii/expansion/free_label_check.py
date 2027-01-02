"""Finite local controls for the free-label and detour proofs. No price oracle."""
from collections import Counter
from itertools import combinations, product
import networkx as nx

stats = Counter()


def partitions(n, used=0):
    """Restricted growth sequence, 0 denotes a site with no incidence."""
    if not n:
        if used >= 2:
            yield ()
        return
    for c in range(min(4, used+1)+1):
        for p in partitions(n-1, max(c, used)):
            yield (c,)+p


def connected_masks(G):
    n = len(G)
    adj = [sum(1 << y for y in G[x]) for x in range(n)]
    for mask in range(1, 1 << n):
        active = mask & -mask
        seen = active
        while active:
            x = active & -active
            active ^= x
            new = adj[x.bit_length()-1] & (mask ^ seen)
            seen |= new
            active |= new
        if mask == seen:
            yield mask, [(x, (adj[x] & mask).bit_count()) for x in range(n) if mask >> x & 1]


def selections(G):
    tab = list(connected_masks(G))
    for col in partitions(len(G)):
        # All possible retained labels in any connected subtest.
        # Retaining every incidence of these labels minimizes the low count.
        labels = sum(1 << c for c in set(col) if c)
        full_z = sum(G.degree(x) + bool(col[x]) < 3 for x in G)
        budget = full_z + 1
        smaller = []
        best = 10
        for m, sites in tab:
            avail = 0
            always = 0
            maybe = []
            for x, b in sites:
                c = col[x]
                if c:
                    avail |= 1 << c
                if b < 2 or (b == 2 and not c):
                    always += 1
                elif b == 2:
                    maybe.append(1 << c)
            if avail.bit_count() < 2:
                continue
            if always > budget + 1:
                continue
            S = avail
            while S:
                if S.bit_count() >= 2:
                    r = always + sum(not (S & b) for b in maybe)
                    smaller.append((m, S, r))
                    if r <= budget:
                        best = min(best, S.bit_count())
                S = (S-1) & avail
        assert 2 <= best <= labels.bit_count()
        stats["labelled open tests"] += 1
        if best <= 2:
            continue
        stats["minimum above two labels"] += 1
        for U, L, z in smaller:
            if z > budget or L.bit_count() != best:
                continue
            for A, T, r in smaller:
                if A & ~U or T & ~L or T == L:
                    continue
                for root in G:
                    if A >> root & 1:
                        d = sum((A >> v) & 1 for v in G[root])
                        d += int(bool((1 << col[root]) & T))
                        assert r - (d < 3) >= budget
                        stats["mixed pieces and roots"] += 1


def current_values():
    for z in range(26):
        B = z + 1
        C = 5 + 3*B
        assert C == 8 + 3*z
        for p, a, i, j in product(range(B+1), repeat=4):
            if p + a + i + j > B:
                continue
            assert 4 + 3*(p+a) + (2 + 3*(i+j))/2 <= C
            stats["single-label debit rows"] += 1
            if i >= B:
                assert 4 + 3*(p+a) + (C-1+1+3*j)/2 <= C
                assert p == a == j == 0
                stats["one mixed debit rows"] += 1
        for e in range(2):
            for a in range(1, 55):
                for b in range(3*a+2, 190, 7):
                    A, Bp = a+1, b+1
                    assert 2*(b-a)-C-3*e+3*z-b == Bp-2*A-7-3*e
                    stats["charged receiver rows"] += 1


def passage_paths(G, col):
    n = len(G)
    F = G.copy()
    for i, c in enumerate(col):
        if c:
            F.add_edge(i, n+c)
    labs = set(F) - set(G)
    choices = [p for a, b in combinations(sorted(labs), 2)
               for p in nx.all_simple_paths(F.subgraph(set(G)|{a,b}), a, b)]
    return F, labs, choices


def options(H, u, v):
    return [[u]] if u == v else list(nx.all_simple_paths(H, u, v))


def cuts(G, col, geodesics=True):
    F, labs, paths = passage_paths(G, col)
    if not paths:
        return
    D = min(map(len, paths))-1
    P = max(map(len, paths))-1
    qpaths = [p for p in paths if len(p) == D+1] if geodesics else paths
    for Q in qpaths[:2]:
        s, t = Q[0], Q[-1]
        index = {x:i for i,x in enumerate(Q)}
        J = set(Q[1:-1])
        for lim in range(min(3, len(G))):
            for S0 in combinations(G,lim):
                S = set(S0)
                pieces = [C for C in nx.connected_components(G.subgraph(set(G)-S)) if C & J]
                assert len(pieces) <= len(S)+1
                for E in [set()]+pieces:
                    keep = S.union(*(C for C in pieces if C != E))
                    L = (set(nx.node_boundary(F,keep)) & labs)|{s,t}
                    H = F.subgraph(keep|L)
                    stats["cuts with an optional omitted part"] += 1
                    meetings = [C & L for C in nx.connected_components(H) if len(C & L) > 1]
                    if meetings:
                        for M in meetings:
                            x,y = sorted(M)[:2]
                            for p in options(H,x,y):
                                u = len(set(p) & M)
                                assert (u-1)*D <= len(p)-1 <= (u-1)*P
                                stats["multi-label retained paths"] += 1
                        continue

                    assert E
                    X = nx.node_connected_component(H,s)
                    Y = nx.node_connected_component(H,t)
                    j = min(index[v] for v in Y & set(Q))
                    i = max(index[u] for u in X & set(Q) if index[u] < j)
                    lo = min(index[v] for v in E & J)
                    hi = max(index[v] for v in E & J)
                    assert j-i <= hi-lo+2
                    assert not (set(Q[i+1:j]) & (X|Y))
                    for a in options(H,s,Q[i]):
                        for b in options(H,Q[j],t):
                            route = a + Q[i+1:j] + b
                            assert nx.is_simple_path(F,route)
                            assert set(route[1:-1]) <= set(G)
                            assert D <= len(route)-1 <= P
                            stats["two independent legs"] += 1
                            if lo < hi and len(E & J) < hi-lo+1:
                                stats["nonconsecutive visits"] += 1


if __name__ == "__main__":
    current_values()
    for G in nx.graph_atlas_g():
        n = len(G)
        if 2 <= n <= 6 and nx.is_connected(G):
            selections(G)
            if n <= 5:
                for col in ((1,)+(0,)*(n-2)+(2,), tuple(i%3+1 for i in G)):
                    cuts(G,col)
    for n in range(6,12):
        G = nx.path_graph(n)
        G.add_edge(1,n-2)
        cuts(G,(1,)+(0,)*(n-2)+(2,),geodesics=False)
    for key in ("mixed pieces and roots","nonconsecutive visits","two independent legs"):
        assert stats[key] > 0
    for k, v in sorted(stats.items()):
        print(k, v)
    print("PASS. Selection, debit, and physical path tests only.")
