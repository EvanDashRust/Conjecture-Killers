"""Finite controls for global_fork_routing.md. Standard Python, no graph library."""
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement
from random import Random

rng = Random(640564)


def turn(parent, arrivals):
    # Parent precedes child. Entries are (donor, arm including arrival).
    pending = defaultdict(list)
    for i, path in arrivals:
        pending[path[-1]].append((i, path))
    out = []
    for v in reversed(list(parent)):
        batch = pending[v]
        if len(batch) == 1 and parent[v] is not None:
            i, path = batch[0]
            pending[parent[v]].append((i, path + [parent[v]]))
        if len(batch) >= 2:
            out.append(batch)
    return out


def edge(u, v):
    assert u != v
    return frozenset([u, v])


def edges(path):
    return {edge(u, v) for u, v in zip(path, path[1:])}


def verify(parent, sites):
    tree = {edge(v, u) for v, u in parent.items() if u is not None}
    groups = turn(parent, [(i, [v]) for i, v in enumerate(sites)])
    used = set()
    seen = set()
    for group in groups:
        r = group[0][1][-1]
        assert len(group) >= 2 and r not in used
        for i, path in group:
            assert path[0] == sites[i] and path[-1] == r
            assert len(path) == len(set(path)) and edges(path) <= tree
            assert not used.intersection(path[:-1])
            used.update(path)
            assert i not in seen
            seen.add(i)
    assert len(sites)-len(seen) in (0, 1)
    assert 4*sum(len(g) if len(g) >= 3 else 1 for g in groups) >= len(sites)
    return Counter(len(g) for g in groups)


def tree_tests():
    counts = Counter()
    runs = 0
    for n in range(1, 7):
        for parents in product(*(range(i) for i in range(1, n))):
            parent = {0: None, **dict(enumerate(parents, 1))}
            for size in range(2, 7):
                for sites in combinations_with_replacement(range(n), size):
                    counts.update(verify(parent, sites))
                    runs += 1
    print("Increasing rooted trees with arrival multisets", runs)
    print("Outputs by number of donors", sorted(counts.items()))


def example(n):
    # Free trees, singleton segments, and directed arrivals on other old paths.
    x = [("x", i) for i in range(n)]
    y = [("y", rng.randrange(1+n//5)) for _ in x]
    z = [("z", i) for i in range(1+n//3)]
    rim = set(x+y+z)
    P = [[x[i]] + [("p", i, k) for k in range(rng.randint(1, 6))]
         + [y[i]] for i in range(n)]
    start = [rng.choice(path[1:-1]) for path in P]
    E = set().union(*(edges(path) for path in P))
    trees = {}
    incoming = defaultdict(list)
    direct = []
    other = []
    for i in range(n):
        if rng.randrange(3) == 0:
            j = rng.randrange(1+n//13)
            if j not in trees:
                tree = {("f", j, 0): None}
                for k in range(1, rng.randint(1, 9)):
                    tree[("f", j, k)] = ("f", j, rng.randrange(k))
                trees[j] = tree
                E.update(edge(v, u) for v, u in tree.items() if u is not None)
            tree = trees[j]
            tip = rng.choice(list(tree))
            E.add(edge(start[i], tip))
            incoming[j].append((i, [start[i], tip]))
        else:
            path = [start[i]] + [("s", i, k) for k in range(rng.randrange(5))]
            if rng.randrange(2):
                dest = rng.choice([v for v in x+y+z if v not in (x[i], y[i])])
                path = path + [dest]
                direct.append((i, path))
            else:
                j = (i+rng.randrange(1, n)) % n
                path = path + [rng.choice(P[j][1:-1])]
                other.append((i, j, path))
            E.update(edges(path))

    def emit(groups):
        out = []
        for g in groups:
            if len(g) >= 3:
                out.extend(g)
            else:
                (i, a), (j, b) = g
                back = P[j][:P[j].index(start[j])][::-1]
                out.append((i, a + b[-2::-1] + back))
        return out

    def test(out, number, loss):
        assert loss*len(out) >= number
        roles = [set(x[i] for i, _ in out), set(y[i] for i, _ in out),
                 set(path[-1] for _, path in out)]
        assert len(roles[0]) == len(out)
        assert sum(map(len, roles)) == len(set.union(*roles))
        seen = set()
        for i, path in out:
            assert path[0] == start[i] and len(path) == len(set(path))
            assert edges(path) <= E and not rim.intersection(path[:-1])
            assert not set(P[i]).intersection(path[1:])
            support = set(P[i]+path)
            assert seen.intersection(support) <= {y[i], path[-1]}
            assert not (support-{path[-1]}).intersection(roles[2])
            seen.update(support)
        return len(out)

    a = []
    total = 0
    for j, batch in incoming.items():
        if len(batch) >= 2:
            total += len(batch)
            a.extend(emit(turn(trees[j], batch)))
        else:
            i, path = batch[0]
            path = path + [rng.choice(z)]
            E.update(edges(path))
            direct.append((i, path))
    for trial in range(5000):
        colors = {v: rng.randrange(3) for v in sorted(rim)}
        b = [(i, path) for i, path in direct if
             (colors[x[i]], colors[y[i]], colors[path[-1]]) == (0, 1, 2)]
        if 27*len(b) >= len(direct):
            break
    for trial in range(5000):
        red = [rng.randrange(2) for _ in range(n)]
        cut = [(i, j, path) for i, j, path in other if red[i] and not red[j]]
        if 4*len(cut) >= len(other):
            break
    blue = defaultdict(list)
    for i, j, path in cut:
        blue[j].append((i, path))
    c = []
    for j, batch in blue.items():
        if len(batch) >= 2:
            tree = dict(zip(P[j][1:-1], [None]+P[j][1:-2]))
            c.extend(emit(turn(tree, batch)))
        else:
            i, path = batch[0]
            c.append((i, path+P[j][:P[j].index(path[-1])][::-1]))
    counts = test(a, total, 4), test(b, len(direct), 27), test(c, len(other), 16)
    assert total+len(direct)+len(other) == n
    assert max(counts)*81 >= n
    return counts


if __name__ == "__main__":
    tree_tests()
    results = [example(rng.randint(2, 95)) for _ in range(1500)]
    print("Independent support checks on three outputs per instance", len(results))
    print("Forks examined in each class", [sum(col) for col in zip(*results)])
