"""Finite checks for sparse interpolation and actual projected detours.

These are controls of geometric and numerical interfaces on synthetic graphs.
They do not require that an input graph be a large dyadic-free minimum.
"""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx


def rates(A, m, k):
    assert len(A) >= k and 0 in A
    diff = {y-x for x, y in combinations(sorted(A), 2)}
    assert 1 in diff
    F = {1 << j: max(x for x in diff if x <= (1 << j))
         for j in range((m-1).bit_length())}
    total = sum(Fraction(t, f) for t, f in F.items())
    assert total <= 2*(2*m-1).bit_length() + Fraction(8*m, k)
    return F


def sparse():
    rng = Random(251602)
    small = 0
    for m in range(2, 13):
        for mask in range(1 << m):
            A = {0} | {j+1 for j in range(m) if (mask >> j) & 1}
            if any(x+1 in A for x in A):
                rates(A, m, len(A))
                small += 1

    trials = pairs = 0
    for m in (7, 16, 25, 44, 65, 117, 180, 256):
        for k in (2, 3, (m+1)//2, m):
            D = (m+k-1)//k + (2*m-1).bit_length()
            C = [set(range(k)), {0, 1} | set(range(m-k+3, m+1))]
            for _ in range(7):
                a = rng.randrange(m)
                A = {0, a, a+1} | set(rng.sample(range(1, m+1), k-1))
                C.append(A)
            F = [rates(A, m, k) for A in C]
            idx = [rng.randrange(len(C)) for _ in range(50*D)]
            W = sum(max(C[i]) for i in idx)
            chosen = [(idx.pop(), 1)]
            for t in F[0]:
                # Use a median of all the original rates, not the unused ones.
                all_i = idx + [i for i, _ in chosen]
                median = sorted(Fraction(t, F[i][t]) for i in all_i)[25*D]
                need = (median.numerator + median.denominator - 1)//median.denominator
                for _ in range(need):
                    j = next(j for j, i in enumerate(idx) if median * F[i][t] >= t)
                    i = idx.pop(j)
                    chosen.append((i, F[i][t]))
            assert len(chosen) <= 22*D
            left = right = 0
            mask = 1
            for i, gap in chosen:
                x = next(a for a in C[i] if a+gap in C[i])
                assert gap <= right-left+1
                mask |= mask << gap
                left, right = left+x, right+x+gap
            assert right-left >= m and mask+1 == 1 << (right-left+1)
            for i in idx:
                assert max(C[i]) <= right-left
                right += max(C[i])
            assert left <= 22*m*D and W-right <= 22*m*D
            trials += 1
            pairs += len(chosen)
    print("Sparse interpolation", small, "small lists", trials,
          "median schedules", pairs, "exceptional pairs")


def height(J, A, B):
    f = nx.multi_source_dijkstra_path_length(J, A, weight=None)
    d = min(f[v] for v in B)
    g = {}
    for t in range(d, -1, -1):
        seen = set(g) | set(B)
        q = deque(sorted(seen))
        while q:
            x = q.popleft()
            if x not in g:
                g[x] = t
            for y in J[x]:
                if f[y] >= t and y not in seen:
                    q.append(y)
                    seen.add(y)
    assert set(g) == set(J)
    for x, y in J.edges:
        assert abs(g[y]-g[x]) <= 1
        if g[y] != g[x]:
            assert f[x] == g[x] and f[y] == g[y]
    for x in J:
        assert g[x] <= f[x]
    return f, g, d


def banks():
    rng, C = Random(9926), Counter()
    for U in nx.graph_atlas_g():
        if len(U) < 3 or not nx.is_connected(U):
            continue
        J = U.copy()
        A, B = {-1, -2}, {-3, -4}
        for x in sorted(A | B):
            J.add_edges_from((x, y) for y in rng.sample(sorted(U), 1+rng.randrange(2)))
        f, g, d = height(J, A, B)
        X = J.copy()
        X.add_edges_from([(-1, -2), (-3, -4)])
        if rng.randrange(2):
            X.add_edge(-2, -4)
        for x in U:
            assert min(nx.shortest_path_length(X, x, a)
                       for a in A | B) >= min(g[x], d-g[x])
        H = U.copy()
        H.add_edges_from((-1 if a in A else -3, x) for a in A | B for x in J[a])
        pack = list(nx.node_disjoint_paths(H, -1, -3))
        cut = nx.minimum_node_cut(H, -1, -3)
        assert len(pack) == len(cut) and cut <= set(U)
        assert not nx.has_path(J.subgraph(set(J) - cut), -1, -3)
        for P in pack:
            assert len(P)-1 >= d
            for t in range(1, d):
                j = max(i for i, v in enumerate(P) if g[v] == t)
                assert f[P[j]] == g[P[j]] == t
                C["last"] += 1
        C["trials"] += 1
        C["proper"] += len(pack)
        C["low"] += sum(g[v] < min(f[v], d) for v in U)
    print("Projection", C["trials"], "atlas banks", C["proper"],
          "disjoint paths", C["last"], "last visits", C["low"], "strict drops")


def rail(G, lane, d):
    # An ordinary geodesic plus three independently replaceable bits in
    # each six-step window. All supporting edges lie in the union of two paths.
    P = [(lane, i, 0) for i in range(d+1)]
    nx.add_path(G, P)
    bits = {}
    for t in range(0, d, 6):
        for j in (1, 2, 3):
            i = t+j
            part = [(lane, i, u) for u in range(1, (1 << (j-1))+1)]
            bits[i] = part
            nx.add_path(G, [P[i]] + part + [P[i+1]])
            for w in part:
                G.add_edges_from([(P[i], w), (w, P[i+1])])
                assert i+1-t < 6 and t+6-i < 6
    return P, bits


def replace(P, bits, l, h, gain):
    # Use complete windows only, at least 50r from either end.
    costs = {}
    for t in range(6*((l+305)//6), h-305, 6):
        # Leave some fixed windows. The three alternatives are independent.
        if t+6 > h-300 or not gain:
            break
        take = min(7, gain)
        costs[t] = take
        gain -= take
    W = []
    for x in range(l, h):
        W.append(P[x])
        t = x-x % 6
        if x % 6 in (1, 2, 3) and costs.get(t, 0) & (1 << (x % 6 - 1)):
            W.extend(bits[x])
    return W+[P[h]], gain, len(costs)


def actual_cycles():
    d = 2820
    H = nx.Graph()
    P, A = rail(H, 1, d)
    W, B = rail(H, 2, d)
    S = {v for v in H if v[0] == 1}
    support = set(P)
    for v in A.values():
        support.update(v)
    assert support == S
    paid = shifted = 0
    for mode in ("coincident", "intersecting", "separated", "near"):
        G = H.copy()
        j, k, a, b = 0, d, 2, 2
        left = [W[j], P[a]]
        right = [P[b], W[k]]
        if mode == "intersecting":
            left = [W[j], A[2][0], P[2]]
            right = [P[2], A[2][1], W[k]]
        if mode == "separated":
            a, b = 12, 678
            left, right = [W[j], P[a]], [P[b], W[k]]
        if mode == "near":
            G.add_edges_from(zip(P, W))
            j, k, a, b = 101, 101+1638, 101, 101+1638
            left, right = [W[j], P[a]], [P[b], W[k]]
        nx.add_path(G, left)
        nx.add_path(G, right)
        assert nx.shortest_path_length(G, P[0], P[-1]) == d
        assert nx.shortest_path_length(G.subgraph(set(G)-S), W[0], W[-1]) == d

        # Time displacement after first hits. The long near approaches
        # intentionally follow W for up to 59 steps before trimming.
        ds = nx.multi_source_dijkstra_path_length(G, sorted(S), weight=None)
        near = [i for i in range(d+1) if ds[W[i]] <= 60]
        if mode != "near":
            span, u, v = max((v-u, u, v) for u, v in zip(near, near[1:]))
            assert span > 2500 and u <= 60 and d-v <= 60
            shifted += u + d-v
        else:
            assert len(near) == d+1
        amount = 4096-(k-j+b-a+len(left)+len(right)-2)
        if mode == "near":
            assert 4*(b-a) <= 10*amount <= 6*(b-a)
            p, rem, l1 = replace(P, A, a, b, amount)
            q, rem, l2 = W[j:k+1], rem, 0
        else:
            p, rem, l1 = replace(P, A, a, b, amount//2)
            q, rem, l2 = replace(W, B, j, k, amount-amount//2+rem)
        assert rem == 0
        C = left[:-1] + p[:-1] + right[:-1] + q[:0:-1]
        assert len(C) == 4096 == len(set(C))
        assert all(G.has_edge(x, y) for x, y in zip(C, C[1:]+C[:1]))
        paid += l1+l2
    print("Physical detours 4 simple cycles of length 4096", paid,
          "modified windows", shifted, "trimmed steps")


def shifts():
    # Interpolate exactly on piecewise-linear integral height functions.
    rng = Random(8672)
    count = 0
    for _ in range(75):
        m = 513
        a = [0]
        for j in range(1, m+1):
            a.append(a[-1] + rng.choice((-1, 0, 1, 1)))
        for j in range(10):
            D = 1 << j
            x = rng.randrange(m+1-D)
            # Integer heights cannot change strict sign inside a unit step.
            score = lambda z: 2*(z-x)+3*abs(a[z]-a[x])-2*D
            y = next(y for y in range(x+1, x+D+1) if score(y) >= 0)
            frac = Fraction(-score(y-1), score(y)-score(y-1))
            F = a[y-1]+frac*(a[y]-a[y-1])
            b = abs(F-a[x])
            assert 2*(y-1+frac-x)+3*b == 2*D
            assert 2*abs(a[x+D]-a[x]) <= 5*b
            count += 1
    print("Exact dyadic interpolation", count, "shifts")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    sparse()
    banks()
    actual_cycles()
    shifts()
