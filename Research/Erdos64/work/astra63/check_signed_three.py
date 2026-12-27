"""Finite checks for pass250_independent.md and signed_three.md. Standard Python 3.10+.

These are arithmetic checks and hand-built interface tests, not a host search.
"""
from collections import deque
from fractions import Fraction
from itertools import combinations, product


def arithmetic():
    # s/(100 log2(2s)) < k iff 2^s < (2s)^(100k).
    for k, m in enumerate((1111, 2451, 3876, 5354), 1):
        assert (1 << m) < (2*m)**(100*k)
        assert (1 << (m+1)) > (2*m+2)**(100*k)
        print("Cut", k, "strict numerical threshold", m, "next", m+1)
    assert 10710**80 < (1 << 1071)
    minimum = Fraction(65536, 300*20)
    assert minimum > 8 and 1/(1-8/minimum) < 4
    assert Fraction(6, 100000) < Fraction(1, 100*140)
    print("Pruning lower weight", minimum, "absorption factor", 1/(1-8/minimum))
    print("Deep radius", 65536+1+2*5354, "signature bound", (2*5354+1)**2)


def edge(a, b):
    assert a != b
    return (a, b) if a < b else (b, a)


def graph(edges):
    g = {}
    for a, b in edges:
        assert a != b
        g.setdefault(a, set()).add(b)
        g.setdefault(b, set()).add(a)
    return g


def connected(g, vertices):
    remaining = set(vertices)
    if not remaining:
        return False
    todo = [remaining.pop()]
    while todo:
        for v in g[todo.pop()] & remaining:
            todo.append(v)
            remaining.remove(v)
    return not remaining


def three_connected(g):
    assert len(g) >= 4
    for k in range(3):
        for gone in combinations(g, k):
            assert connected(g, set(g) - set(gone))


def bridgeless_cubic(edges):
    g = graph(edges)
    assert all(len(row) == 3 for row in g.values())
    for e in edges:
        assert connected(graph(edges - {e}), g)
    return g


def edge_cut(g, s):
    return sum(len(g[v]-s) for v in s)


def diamond(i):
    return set(combinations(range(i, i+4), 2)) - {edge(i, i+1)}


def intersection_fixture():
    # H is a hexagonal prism with one edge replaced by a diamond.
    E = {edge(i+j, (i+1) % 6+j) for i in range(6) for j in (0, 6)}
    E |= {edge(i, i+6) for i in range(6)}
    E.remove(edge(0, 5))
    E |= diamond(12) | {edge(0, 12), edge(5, 13)}
    g = bridgeless_cubic(E)
    W = set(g)-{4}
    full = {v for v in W if g[v] <= W}
    families = {2: [], 3: [], 4: []}
    for size in range(3, len(full)+1):
        for vertices in combinations(sorted(full), size):
            s = set(vertices)
            k = edge_cut(g, s)
            if k in families and connected(g, s) and size >= k:
                # 2e=3s-k, and a connected graph is cyclic iff e>=s.
                families[k].append(s)
    v2 = set().union(*families[2])
    v3all = set().union(*families[3])
    v3 = set().union(*(s for s in families[3] if not s & v2))
    A = {0, 1, 6, 7}
    B = {12, 13, 14, 15}
    T = B | {0}
    assert A in families[4] and T in families[3] and v2 == B
    assert A & v3all == {0} and not A & (v2 | v3)
    assert edge_cut(g, A | T) == 4 and A | T in families[4]
    print("Local-only 4/3/2 example. Direct intersection empty, union cut",
          edge_cut(g, A | T), "union order", len(A | T))


def check_path(g, p):
    assert len(p) == len(set(p))
    assert all(b in g[a] for a, b in zip(p, p[1:]))


def shortest(g, p):
    check_path(g, p)
    seen = {p[0]}
    frontier = seen.copy()
    for _ in range(len(p)-1):
        assert p[-1] not in seen
        frontier = set().union(*(g[v] for v in frontier))-seen
        seen |= frontier
    assert p[-1] in seen


def reroute(g, arms, toward_w):
    # The two arms start at w. The contact path ends there.
    assert arms[0][0] == arms[1][0] == toward_w[-1]
    assert set(arms[0]) & set(arms[1]) == {toward_w[-1]}
    for a in (*arms, toward_w):
        check_path(g, a)
    for j, v in enumerate(toward_w):
        for i, arm in enumerate(arms):
            if v in arm:
                changed = arm[:arm.index(v)+1] + toward_w[:j][::-1]
                assert set(changed) & set(arms[1-i]) == {changed[0]}
                check_path(g, changed)
                return changed, arms[1-i]
    raise AssertionError("No arm met")


def verify(g, pairs):
    differences = []
    for first, second in pairs:
        for p in (first, second):
            check_path(g, p)
        assert first[0] == second[0] and first[-1] == second[-1] and first[0] != first[-1]
        differences.append(len(second)-len(first))
    assert len(pairs) <= 3 and sum(differences) == 2
    return tuple(differences+[0]*(3-len(pairs)))


def three_ears(g, Q, b, left, right):
    # Arms start at w and end on Q, with wb the third arm.
    w = left[0]
    assert right[0] == w and b in g[w]
    assert set(left) & set(right) == {w}
    assert (set(left[:-1]) | set(right[:-1])).isdisjoint(Q)
    shortest(g, Q)
    i, j, k = Q.index(left[-1]), Q.index(b), Q.index(right[-1])
    assert i < j < k
    through_ab = Q[:i] + left[::-1] + Q[j:]
    through_bc = Q[:j+1] + right + Q[k+1:]
    through_ac = Q[:i] + left[::-1] + right[1:] + Q[k+1:]
    pairs = [(Q, through_ab), (Q, through_bc), (through_ac, Q)]
    verify(g, pairs)
    return pairs


def apex_arms(edges, z, Q, b, to_c, to_z):
    g = graph(edges)
    three_connected(g)
    ports = g[z]
    assert Q[0] in ports and Q[-1] in ports
    assert to_c[0] == to_z[0] and b in g[to_c[0]]
    assert set(to_c) & set(to_z) == {to_c[0]}
    assert set(to_z).isdisjoint(Q) and set(to_c[:-1]).isdisjoint(Q)
    assert to_z[-1] == z and to_z[-2] in ports
    check_path(g, to_z)
    K = graph({e for e in edges if z not in e})
    shortest(K, Q)
    i, j = Q.index(b), Q.index(to_c[-1])
    assert i < j
    first_change = Q[:i+1]+to_c+Q[j+1:]
    common = to_z[:-1][::-1]
    pairs = [(Q, first_change),
             (common+to_c[1:]+Q[j+1:], common+Q[i:])]
    return verify(K, pairs)


def fan_fixtures():
    # K4 apex, with q=w.
    complete = set(combinations(range(4), 2))
    v1 = apex_arms(complete, 3, [0, 1], 0, [2, 1], [2, 3])
    assert v1 == (1, 1, 0)
    # Triangular prism with q distinct from w and just one nonzero comparison.
    prism = {(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5), (0, 3), (1, 4), (2, 5)}
    v2 = apex_arms(prism, 0, [1, 2], 1, [4, 5, 2], [4, 3, 0])
    assert v2 == (2, 0, 0)
    # Force an originally absent apex contact by switching inside a non-b arm.
    base = set(product(range(3), range(3, 6)))
    E = base | {edge(6, v) for v in (1, 2, 3)}
    new, kept = reroute(graph(E), ([6, 2, 4], [6, 1]), [0, 5, 2, 6])
    v3 = apex_arms(E, 0, [3, 1, 4], 3, kept, new)
    assert v3 == (1, 1, 0)
    # U={6} with no contact at z. All three comparisons are on Q endpoints.
    E = base | {edge(6, v) for v in (3, 1, 4)}
    three_connected(graph(E))
    K = graph({e for e in E if 0 not in e})
    v4 = verify(K, three_ears(K, [3, 1, 4], 1, [6, 3], [6, 4]))
    assert v4 == (1, 1, 0)
    print("Apex controls: q=w, singleton, reroute to z, no z contact", v1, v2, v3, v4)

    # Cube with marker 01. Both initial non-b contacts follow b=2 on Q.
    E = {edge(i, i ^ b) for i in range(8) for b in (1, 2, 4)}
    three_connected(graph(E))
    K = graph(E - {(0, 1)})
    left, right = reroute(K, ([6, 4, 5, 1], [6, 7, 3]), [0, 4, 6])
    signed = verify(K, three_ears(K, [0, 2, 3, 1], 2, left, right))
    assert signed == (2, 2, -2)
    print("Cube reroute toward opposite-side contact", signed)


def lifted_two_cut_fixtures():
    cases = [
        # L contains no outer port.
        ((diamond(0)-{(2, 3)}) | diamond(4) | {(2, 4), (3, 5)}, 4, [0, 2], [3, 1]),
        # L contains one outer port.
        (diamond(0) | diamond(4) | {(1, 4)}, 0, [], [4, 6, 5]),
        # The outer ports 0,1 are already adjacent inside K.
        (diamond(2) | {(0, 1), (0, 2), (1, 3)}, 2, [0], [1]),
    ]
    for E, x, prefix, suffix in cases:
        K = graph(E)
        ports = {v for v in K if len(K[v]) == 2}
        assert len(ports) == 2 and all(len(K[v]) == 3 for v in K if v not in ports)
        a, b = sorted(ports)
        H = bridgeless_cubic(E | diamond(8) | {(a, 8), (b, 9)})
        assert edge_cut(H, set(K)) == 2 and edge_cut(H, set(range(x, x+4))) == 2
        three_connected(graph(diamond(x) | {(x, x+1)}))
        pairs = three_ears(graph(diamond(x)), [x, x+2, x+1], x+2, [x+3, x], [x+3, x+1])
        extended = [(prefix+p+suffix, prefix+q+suffix) for p, q in pairs]
        assert set((extended[0][0][0], extended[0][0][-1])) == ports
        assert verify(K, extended) == (1, 1, 0)
    print("Two-cut substitution passed with zero, one, and adjacent outer ports.")


def residual_conventions():
    # y is already used by source s0 and target t0. The unused s1 enters x.
    # The used target can be visited on a residual walk to y-out.
    forward = [('s0', 'yi'), ('yi', 'yo'), ('yo', 't0'),
               ('s1', 'xi'), ('xi', 'xo'), ('xo', 't0')]
    used = forward[:3]
    residual = [(x, y, 1) for x, y in forward if (x, y) != ('yi', 'yo')]
    residual += [(y, x, 0) for x, y in used]

    def cost(forbid_target):
        distances = {'s1': 0}
        queue = deque(['s1'])
        while queue:
            x = queue.popleft()
            for a, b, c in residual:
                if a == x and not (forbid_target and b == 't0'):
                    if distances[x]+c < distances.get(b, 999):
                        distances[b] = distances[x]+c
                        queue.append(b)
        return distances.get('yo')

    assert cost(False) == 3 and cost(True) is None
    print("Residual control: cost 3 via a used target, no target-free walk.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    arithmetic()
    intersection_fixture()
    fan_fixtures()
    lifted_two_cut_fixtures()
    residual_conventions()
    print("All assertions passed.")
