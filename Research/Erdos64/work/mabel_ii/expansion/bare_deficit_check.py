"""Exact checks of the charges in bare_deficit.md. No physical input is assumed verified."""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng = Random(640156)
stats = Counter()


def rank_bill(K):
    C0 = 100*(K+1)**3
    for W in (2, 3, 19, 10000):
        for H in (0, 1, W, W**2):
            # Small children, whole movements on unary chains, then large nodes.
            paid = K*W+2*K*K*W+(1+2*K+2*K*K)*(H+2*K+2)+2*K*W
            assert paid <= C0*(W+H)
            stats["frontier cost bounds"] += 1


def recurrence(c, eta, K):
    alpha = c
    C = 0
    C0 = 100*(K+1)**3
    while alpha < F(1, 2):
        L = K+2*K*C+3+1/eta
        assert L >= 2*alpha*K+2*K*C+1 and L >= 1/eta
        nxt = min(F(1, 2), alpha*(1+eta))
        assert nxt > alpha and 1-2*nxt >= 0
        # Independent choices of discarded bill and number of stopped high nodes.
        for _ in range(3):
            Z = rng.randint(1, 300)
            a = rng.randint(0, 10**8)
            cost = rng.randint(0, C0*Z)
            count = rng.randint(0, K)
            Q = rng.randint(0, 10**9) if count else 0
            t = Q+2*a+cost
            assert nxt*Q-count*L*Z+a >= nxt*t-(C0+K*L)*Z
            stats["induction steps"] += 1
        C = C0+K*L
        alpha = nxt
    assert C > 0
    return C


def witness(C):
    for _ in range(12):
        w = rng.randint(1, 10**4)
        Cprime = rng.randint(1, 100)
        T = rng.randint(2*Cprime, 2*Cprime+100)
        A0 = 4*C*(T+1)
        eps = F(1, rng.randint(6, 200))
        p = 10**6*(int(A0*w)+1)
        D = A0*w+eps*p+1
        assert D <= F(p, 2)
        Hmin = D/C-1-w
        assert Hmin >= D/(2*C) >= 2*(T+1)*w+eps*p/(2*C)
        assert Hmin/Cprime-w-1 >= Hmin/(2*Cprime)
        stats["simultaneous witness bounds"] += 1


def random_tree():
    # Full maximizing template stopped at large leaves. The bare cost
    # is charged only once. Zero joins are allowed.
    tree = {0: []}
    for _ in range(rng.randint(1, 120)):
        node = rng.choice(list(tree))
        child = len(tree)
        tree[node].append(child)
        tree[child] = []
    W = rng.randint(2, 32)
    values, units, bare = {}, {}, {}
    K = sum(not v for v in tree.values())
    assert K >= 1
    chains = 0
    starts_unary = {0}
    for parent, kids in tree.items():
        if len(kids) >= 2:
            starts_unary.update(kids)
        if parent in starts_unary and len(kids) == 1:
            chains += 1
    assert chains <= 2*K
    assert sum(len(v) >= 2 for v in tree.values()) < K
    H = rng.randint(1, 40)
    small_sum = 0
    plain = 0
    leaf_sum = 0
    for i in reversed(tree):
        ks = tree[i]
        if not ks:
            values[i] = rng.randint(5*W, 500*W)
            leaf_sum += values[i]
            continue
        small = 0
        if small_sum < K*W and rng.randint(0, 1):
            small = rng.randint(0, min(4*W, K*W-small_sum))
            small_sum += small
        if len(ks) == 1 and not small and rng.randint(0, 1):
            bare[i], units[i] = 0, 2
            plain += 1
        else:
            bare[i] = rng.randint(1, H)
            units[i] = rng.randint(0, 2*(len(ks)+bool(small)))
        values[i] = sum(values[j] for j in ks)+small+units[i]+bare[i]
    assert 0 <= values[0]-leaf_sum-2*plain <= sum(bare.values())+sum(units.values())+K*W
    stats["actual template trees"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for k in range(2, 301):
        rank_bill(k)
    for k in (2, 8, 19, 123):
        for c in (F(1, 4), F(1, 13), F(1, 99)):
            for eta in (F(1, 2), F(1, 5), F(1, 41)):
                witness(recurrence(c, eta, k))
    for _ in range(1500):
        random_tree()
    for key in sorted(stats):
        print(key, stats[key])
