"""Actual circuits and directed marks for recursive_cycle_subspaces.md.
Run beside check_dense_cycle_subspaces.py. Standard Python 3.10+.
"""

from itertools import product
from random import Random

from check_dense_cycle_subspaces import Construction, verify


class Coherent(Construction):
    def base(self, forms, t):
        classes = sorted(set(forms))
        length = len(classes)
        labels = classes * (1 + t)
        out = [[None] * len(forms) for _ in range(t)]
        tips = []
        for label in labels:
            x, y = self.vertex(), self.vertex()
            self.edge(x, y, label)
            tips.extend((x, y))
        for j in range(1, len(labels)):
            for a, seq in [(1, range(j - 1, -1, -1)), (0, range(j))]:
                for i in seq:
                    u, v = self.vertex(), self.vertex()
                    self.switch(
                        tips[2 * i], u, tips[2 * j + a], v, labels[i], labels[j]
                    )
                    tips[2 * i], tips[2 * j + a] = u, v
        for i, l in enumerate(labels):
            x, y = tips[2 * i : 2 * i + 2]
            if i < length:
                self.edge(y, x, l)
            else:
                chosen = [j for j, w in enumerate(forms) if w == l]
                self.repeat(y, x, l, chosen, out[i // length - 1])
        return out

    def contact(self, left, right, receiver, marked):
        l1, r1, u = self.edges.pop(left)
        l2, r2, test = self.edges.pop(right)
        l3, r3, v = self.edges.pop(receiver)
        assert u == test and u != v
        m = self.vertex()
        pivot = self.vertex() if marked else l3
        hor = self.switch(l1, r1, pivot, m, u, v)
        self.switch(l2, r2, r3, m, u, v)
        if not marked:
            return None
        # Feed the two ends of the original joining edge, then the
        # auxiliary receiver wire, into the three controlled exchanges.
        p, q, d = self.edges.pop(hor)
        assert d == u ^ v
        w = l3
        for j in range(3):
            a = self.vertex()
            b = self.vertex() if j != 2 else pivot
            self.switch(q if j == 1 else p, a, w, b, d, v)
            if j == 1:
                q = a
            else:
                p = a
            w = b
        return self.edge(p, q, d)

    def merge(self, fork, old, perm):
        t = len(old)
        assert len(fork) == 4 * t
        m = len(perm)
        assert m == len(old[0])
        filled = []
        for sweep in fork:
            row = [None] * m
            for j, edge in enumerate(sweep):
                group = [i for i, k in enumerate(perm) if j == k]
                self.repeat(*self.edges.pop(edge), group, row)
            filled.append(row)
        new = []
        for j, row in enumerate(old):
            output = []
            for i, edge in enumerate(row):
                x, y, v = self.edges.pop(edge)
                join = self.vertex()
                dummy = self.edge(x, join, v)
                true = self.edge(join, y, v)
                self.contact(filled[2 * j][i], filled[2 * t + 2 * j][i], dummy, False)
                output.append(
                    self.contact(
                        filled[2 * j + 1][i], filled[2 * t + 2 * j + 1][i], true, True
                    )
                )
            new.append(output)
        return new

    def directions(self, tracks, r):
        # Traverse actual cycles before suppressing degree-two beads.
        tags = {v: (i, j) for i, row in enumerate(tracks) for j, v in enumerate(row)}
        assert len(tags) == len(tracks) * len(tracks[0])
        forms = [self.edges[e][2] for e in tracks[0]]
        for row in tracks:
            assert forms == [self.edges[e][2] for e in row]
        t = len(tracks)
        orders = set()
        for z in range(1, 1 << r):
            active = [i for i, w in enumerate(forms) if (z & w).bit_count() % 2]
            assert active
            adj = {}
            total = 0
            for e, (u, v, l) in self.edges.items():
                if (l & z).bit_count() % 2:
                    adj.setdefault(u, []).append((e, v, True))
                    adj.setdefault(v, []).append((e, u, False))
                    total += 1
            assert all(len(a) == 2 for a in adj.values())
            e0 = tracks[0][active[0]]
            initial = self.edges[e0][0]
            v = initial
            e = next(k for k, _, _ in adj[v] if k != e0)
            count = 0
            order = []
            while True:
                a, b = adj[v]
                e, v, sign = a if b[0] == e else b
                if e in tags:
                    assert sign, (z, e, t, tags[e])
                    order.append(tags[e])
                count += 1
                assert count <= total
                if v == initial:
                    break
            assert count == total
            assert len(order) == t * len(active)
            if t > 1:
                start = next(
                    j
                    for j, p in enumerate(order)
                    if p[0] == 0 and order[j - 1][0] == t - 1
                )
                order = order[start:] + order[:start]
            word = [k for _, k in order[: len(active)]]
            assert sorted(word) == active
            assert order == [(j, k) for j in range(t) for k in word]
            orders.add(tuple(word))
        return len(orders)


def checked(G, tracks, r, tag):
    patterns = G.directions(tracks, r)
    n, edges = G.suppress()
    answer = verify(n, edges, r)
    print(
        tag,
        "rank",
        r,
        "sweeps",
        len(tracks),
        "marks_per_sweep",
        len(tracks[0]),
        "order",
        n,
        "circuits",
        sum(answer.values()),
        "distinct_active_orders",
        patterns,
    )


def example(t, side, seed):
    rng = Random(seed)
    h = 3 if side else 2
    tuples = list(product([1, 2, 3], repeat=h))
    rng.shuffle(tuples)
    G = Coherent()
    u = 4 * t if side == "fork" else t
    old = G.base([v[0] for v in tuples], u)
    # Left child has three marks replicated to fill the new output.
    arms = G.base([4, 8, 12], 4 * u)
    pair = G.merge(arms, old, [v[1] - 1 for v in tuples])
    if not side:
        checked(G, pair, 4, f"two-group-{seed}")
    elif side == "fork":
        second = G.base([v[2] << 4 for v in tuples], t)
        merged = G.merge(pair, second, list(range(len(tuples))))
        checked(G, merged, 6, f"recursive-fork-{seed}")
    else:
        arms = G.base([16, 32, 48], 4 * t)
        merged = G.merge(arms, pair, [v[2] - 1 for v in tuples])
        checked(G, merged, 6, f"recursive-receiver-{seed}")


if __name__ == "__main__":
    for s in range(1, 7):
        example(s, None, s + 37)
    example(1, "fork", 7429)
    example(2, "receiver", 9271)
    example(3, "receiver", 728)
    example(2, "fork", 168)
