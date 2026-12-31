"""Finite operations in polynomial_fragmentation. No input files."""
from random import Random
from fractions import Fraction

rng = Random(77006)


def component_sizes(G, deleted):
    outside = set(G) - deleted
    while outside:
        R = {outside.pop()}
        q = list(R)
        while q:
            x = q.pop()
            for v in G[x] & outside:
                R.add(v)
                outside.remove(v)
                q.append(v)
        yield len(R)


def dfs_trials():
    trials = 0
    paid = 0
    for _ in range(300):
        R = rng.randrange(2, 7)
        n = rng.randrange(20, 500)
        D = rng.randrange(2, 10)
        ancestry = []
        desc = [set() for _ in range(n)]
        adjacency = {i: set() for i in range(n)}
        available = [None]
        for v in range(n):
            parent = rng.choice(available)
            A = [] if parent is None else ancestry[parent]
            ancestry.append(A + [v])
            for j in A + [v]:
                desc[j].add(v)
                if j != v and (j == parent or rng.randrange(2)):
                    adjacency[j].add(v)
                    adjacency[v].add(j)
            if len(ancestry[v]) < D:
                available.append(v)
        bound = D * R
        active = set(adjacency)
        deleted = set()
        while True:
            large = [v for v in adjacency if len(desc[v] & active) > bound]
            if not large:
                break
            x = max(large, key=lambda v: len(ancestry[v]))
            active.difference_update(desc[x])
            active.difference_update(ancestry[x])
            deleted.update(ancestry[x])
        assert max(component_sizes(adjacency, deleted), default=0) <= bound
        assert R * len(deleted) <= n
        trials += 1
        paid += len(deleted)
    print("bounded-height forests", trials, "removed", paid)


def fold_trials():
    tests = 0
    duplicates = 0
    kept = 0
    for _ in range(2000):
        n = rng.randrange(15, 110)
        G = {i: set() for i in range(n)}
        for i in G:
            for j in rng.sample(range(n), 2):
                if i != j:
                    G[i].add(j)
                    G[j].add(i)
        S = set(range(n))
        labels = {}
        poles = set()
        losses = {i for i in G if len(G[i]) < 3}
        for step in range(5):
            if len(S) < 4:
                break
            K = set(rng.sample(sorted(S), max(1, len(S) // 7)))
            S1 = S - K
            stages = [K | poles]
            for i in range(3):
                sites = S1 - stages[-1]
                hits = set(rng.sample(sorted(sites), len(sites) // 7))
                stages.append(stages[-1] | hits)
            W = S1 - stages[-1]
            if len(W) < 3:
                continue
            # Use any two poles. Extra omitted edges are paid as losses
            # in this finite test rather than assuming an expansion input.
            P = set(rng.sample(sorted(stages[-1] - stages[0]),
                               min(2, len(stages[-1] - stages[0]))))
            for i in range(3):
                if not ((P - stages[i]) & stages[i + 1]):
                    break
            assert not ((P - stages[i]) & stages[i + 1])
            next_poles = P - stages[i]
            next_labels = {}
            next_losses = losses & W
            for v in W:
                chosen = set(G[v] & stages[i])
                if v in labels:
                    chosen.add(labels[v])
                if len(chosen) > 1:
                    duplicates += 1
                    next_losses.add(v)
                elif chosen:
                    x, = chosen
                    assert x in G[v] and x not in W | next_poles
                    next_labels[v] = x
                else:
                    pass
                if G[v] - W - next_poles - chosen:
                    next_losses.add(v)
                if v not in next_losses:
                    assert len(G[v] & (W | next_poles)) + int(v in next_labels) == len(G[v])
                    kept += 1
            S, labels, poles, losses = W, next_labels, next_poles, next_losses
            tests += 1
    print("label restrictions", tests, "duplicates detected", duplicates,
          "full degree checks", kept)


def token_trials():
    # Exercise the telescoping with a larger exponent for the
    # split charge so that duplicates can occur at these sizes.
    # The proof for m^(-1/1000) uses the displayed geometric series.
    total_dup = total_splits = total_poles = 0
    for _ in range(120):
        n = rng.randrange(500, 3000)
        R = rng.randrange(8, 17)
        threshold = 100
        nodes = [(n, 0)]
        split_cost = copies = paid = slots = 0
        while nodes:
            m, e = nodes.pop()
            if m <= threshold:
                paid += e
                continue
            if rng.randrange(3):
                small = rng.randrange(1, m // 2 + 1)
                b = rng.randrange(min(small // 4, int(small * m ** -.5)) + 1)
                e1 = min(e, rng.randrange(small + 1))
                nodes.append((small + b, min(small + b, e1 + b)))
                nodes.append((m - small, min(m - small, e - e1 + b)))
                copies += b
                split_cost += small * m ** -.5
                total_splits += 1
            else:
                while m > R + 5:
                    u = rng.randrange(R - 2, min(m, threshold // 2))
                    z = min(e, u)
                    e -= z
                    m -= u
                    nodes.append((u, z))
                    slots += 2
                paid += e
        assert paid <= 2 * copies
        assert copies <= split_cost + 1e-8
        assert split_cost <= (n + copies) / (threshold ** .5 * (1 - (.75 ** .5)))
        assert slots <= 4 * (n + copies) / (R - 2)
        total_dup += copies
        total_poles += slots
    estimate = 1 / (1 - .75 ** .001)
    assert estimate < 3500
    assert Fraction(1, 10) * 1000 > 91 and Fraction(384, 1000) < 1
    print("split trials", total_splits, "duplicated", total_dup, "pole charges", total_poles)


if __name__ == "__main__":
    dfs_trials()
    fold_trials()
    token_trials()
