"""Stress the location convention in free_failure_tree.md.

The shifted contact d is bracketed by w tips, but d and w can be far apart.
These are route models with integer rail coordinates and private tagged
interiors. They test the geometric implication only. No claim is made that
the synthetic prices and gaps arise from an optimal packing.
"""
from itertools import combinations
from random import Random
from collections import defaultdict

rng = Random(642226)


def line(a, b):
    step = 1 if b >= a else -1
    return list(range(a, b + step, step))


def append(walk, arc):
    assert walk[-1] == arc[0]
    walk.extend(arc[1:])


def bridge(a, b, name, n):
    return [a] + [(name, j) for j in range(1, n)] + [b]


def pairs(S, edge, count):
    # Use an arbitrary selection of successive pairs, never a boundary rank.
    assert len(S) >= count + 2
    return [(S[i], S[i+1]) for i in range(1, count, 2)
            if i+1 <= count and (edge >> ((i-1)//2)) & 1]


def connector(X, Y, a, b, paid, change):
    # Either rail can be active. A rung has a private reference tail at
    # odd ranks. Remove the actual price of each segment replaced.
    walk = [a]
    expected = abs(b-a)
    forward = b > a
    for i, j in paid:
        assert ((a < X[i] < X[j] < b) if forward else (a > X[i] > X[j] > b))
        assert (Y[i] > Y[j]) == forward
        append(walk, line(walk[-1], X[i]))
        for k in (i, j):
            u, v = (X[k], Y[k]) if k == i else (Y[k], X[k])
            cost = abs(v-u) - change
            assert cost > 6
            if k % 2:
                join = ("primary label", k)
                start, end = (u, v) if forward == (k == i) else (v, u)
                arm = bridge(start, join, ("stem", k), cost-3)
                append(arm, bridge(join, end, ("primary reference", k), 3))
                if u != start:
                    arm.reverse()
                append(walk, arm)
            else:
                append(walk, bridge(u, v, ("direct rung", k), cost))
            expected += cost
            if k == i:
                append(walk, line(Y[i], Y[j]))
        expected += abs(Y[i]-Y[j])-abs(X[i]-X[j])
    append(walk, line(walk[-1], b))
    assert len(walk)-1 == expected
    assert len(walk) == len(set(walk))
    return walk


def local(X, W, D, S):
    assert len(S) >= 12
    h = len(S)//2
    i, j, k = S[h], S[0], S[-1]
    s, t = S[h-1], S[h+1]
    assert W[t] < D[i] < W[s]
    a = len(S)//4
    counts = [0, 0]
    for mask in range(1 << (a//2)):
        edges = pairs(S, mask, a)
        for gap in (0, 4):
            # Opposite-bin access. Reversal already brackets z on X.
            for z in (X[s]+1, X[i]-1, X[i]+1, X[t]-1):
                assert X[s] < z < X[t] and z not in X
                walk = connector(X, W, X[j], z, edges, gap)
                append(walk, bridge(z, D[i], ("cheaper", i), 6))
                append(walk, line(D[i], W[k]))
                assert len(walk) == len(set(walk))
                counts[0] += 1
            # Nearby access. The destination need not be close to W[i].
            for z in (D[i]-3, D[i]+3):
                if z in W or z in D.values():
                    continue
                p, q = max(z, D[i]), min(z, D[i])
                assert W[S[a+1]] > p > q > W[S[-2]]
                walk = connector(W, X, W[j], p, edges, gap)
                append(walk, bridge(p, q, ("cheaper", i), 5))
                append(walk, line(q, W[k]))
                assert len(walk) == len(set(walk))
                counts[1] += 1
    return counts


def remote(X, W, D, S):
    # Endpoints z are remote from d and are in a reserved target bin.
    # The actual W[i] of either extreme need not lie in d's subbin.
    cap = 300
    parts = defaultdict(list)
    for i in S:
        parts[D[i]//cap].append(i)
    groups = [s for s in parts.values() if len(s) >= 4]
    used = set()
    all_walks = []
    shifted = 0
    if not groups:
        return 0, 0
    for idx, s in enumerate(groups):
        i, j = s[0], s[-1]
        p, q = D[i], D[j]
        assert p//cap == q//cap
        shifted += (W[i]//cap != p//cap or W[j]//cap != q//cap)
        assert all(p > W[k] > q for k in s[1:-1])
        paid = pairs(s, (1 << len(s))-1, len(s)-2)
        active = connector(W, X, p, q, paid, rng.choice((0, 3, 4)))
        for value in active:
            if isinstance(value, int):
                assert (q <= value <= p and value//cap == p//cap) or X[i] < value < X[j]
        assert used.isdisjoint(active)
        used.update(active)
        left = -100*idx-20
        right = -100*((idx+1) % len(groups))-20 + (idx % 2)*4
        W0 = bridge(left, p, ("extra", i), 9)
        append(W0, active)
        append(W0, bridge(q, right, ("extra", j), 11))
        all_walks.append(W0)
    cycle = all_walks[0]
    for walk in all_walks[1:]:
        append(cycle, line(cycle[-1], walk[0]))
        append(cycle, walk)
    append(cycle, line(cycle[-1], cycle[0]))
    assert len(set(cycle)) == len(cycle)-1
    return len(groups), shifted


def layout_checks():
    # A distance rule based only on w does not imply the coloring condition.
    w, d, z, T = 2000, 1250, 1290, 400
    assert 1000 < d < 3000 and abs(w-z)>T
    assert abs(d-z) <= T and d//(T//4) == z//(T//4)
    print("distance warning", (w,d,z,T), "w distance", abs(w-z),
          "d distance", abs(d-z), "shared subbin", d//(T//4))
    count = 0
    # For every permitted pair of brackets the spacing forces strict order.
    for w0,w1,w2,w3,w4 in combinations(range(17),5):
        for a in range(w0+1,w2):
            for b in range(w2+1,w4):
                assert a < w2 < b
                count += 1
    print("endpoint bracket comparisons", count)


def trial():
    totals = [0]*5
    for _ in range(16):
        n = 85
        X, W = [0], [2550]
        for j in range(1, n):
            X.append(X[-1] + rng.randrange(4,10))
            W.append(W[-1] - rng.randrange(4,11) - (rng.randrange(65,130) if j in (22,46) else 0))
        assert W[-1] > X[-1]
        D = {i: rng.choice([W[i+1]+1, W[i-1]-1, W[i]+1, W[i]-1])
             for i in range(1,n-1)}
        for phase in range(3):
            S = list(range(1+phase,n-1,3))
            # Additional thinning can only widen the brackets.
            keep = sorted(rng.sample(S, rng.randrange(14,len(S)+1)))
            for i,j,k in zip(keep, keep[1:], keep[2:]):
                assert D[i] > W[j] > D[k] and W[i] > D[j] > W[k]
            x,y = local(X,W,D,keep)
            r,o = remote(X,W,D,keep)
            for j,z in enumerate((x,y,r,o,1)):
                totals[j] += z
    print("opposite routes, nearby routes, remote groups, groups with an original")
    print("end w outside the active subbin, thinned lists", *totals)
    assert all(totals)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    layout_checks()
    trial()
    print("PASS. Contact-order and route controls only.")
