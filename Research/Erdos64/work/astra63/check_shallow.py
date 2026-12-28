"""Small weighted contraction and path-history controls for shallow_deletion."""
from collections import Counter
from itertools import combinations
from random import Random


def orient(V, E):
    active = set(V)
    arcs = {}
    a = 1
    while active:
        degree = Counter(x for edge in E if active.issuperset(edge) for x in edge)
        v = min(active, key=lambda i: (degree[i], i))
        active.remove(v)
        a = max(a, degree[v])
        for t in sorted(active):
            key = tuple(sorted((v, t)))
            if key in E:
                arcs[v, t] = E[key]
    assert len(arcs) == len(E)
    return arcs, a


def stars(V, E):
    arcs, a = orient(V, E)
    colors = {}

    def value():
        return sum(w * (2*colors.get(i, .5)) * (2-2*colors.get(j, .5))
                   for (i, j), w in arcs.items())

    # Greedy conditional expectation, exact for small integer weights here.
    for v in sorted(V):
        colors[v] = 0
        zero = value()
        colors[v] = 1
        if value() < zero:
            colors[v] = 0
    best = {}
    for (v, t), w in arcs.items():
        if colors[v] and not colors[t]:
            best[v] = max((w, t), best.get(v, (-1, -1)))
    assert 4*a*sum(w for w, _ in best.values()) >= sum(E.values())
    return {v: t for v, (_, t) in best.items()}, a


def tree(X, root, nbr):
    paths = {root: (root,)}
    todo = [root]
    for v in todo:
        for t in sorted(nbr[v] & X):
            if t not in paths:
                paths[t] = paths[v] + (t,)
                todo.append(t)
    assert len(paths) == len(X)
    return paths


def cluster(V, E, nbr, k, count):
    label = {v: v for v in V}
    for j in range(1, k+1):
        inter = Counter()
        for (a, b), w in E.items():
            if label[a] != label[b]:
                inter[tuple(sorted((label[a], label[b])))] += w
        if not inter:
            break
        parents, a = stars(set(label.values()), inter)
        assert set(parents).isdisjoint(parents.values())
        label = {v: parents.get(i, i) for v, i in label.items()}
        after = sum(w for (u, v), w in E.items() if label[u] != label[v])
        assert 4*a*after <= (4*a-1)*sum(inter.values())
        count['rounds'] += 1
        for root in sorted(set(label.values())):
            X = {v for v in V if label[v] == root}
            assert max(map(len, tree(X, root, nbr).values()))-1 <= (3**j-1)//2
    return label


def trial(n, E, k, count):
    nbr = {v: set() for v in range(n)}
    for u, v in E:
        nbr[u].add(v)
        nbr[v].add(u)
    lost = 0
    prefix = {}

    def visit(V, anc, history, old):
        nonlocal lost
        edges = {x: w for x, w in E.items() if V.issuperset(x)}
        label = cluster(V, edges, nbr, k, count)
        lost += sum(w for (u, v), w in edges.items() if label[u] != label[v])
        for root in sorted(set(label.values())):
            X = {v for v in V if label[v] == root}
            paths = tree(X, root, nbr)
            current = [set(p[root]) for p in history]
            r = len(history)
            for i, Y in enumerate(current):
                for j, Z in old:
                    if j < i:
                        assert Y.isdisjoint(Z)
                        count['disjoint pairs'] += 1
            assert all(root not in Z for _, Z in old)
            removed = sorted(X.intersection({root}.union(*current)))
            assert len(removed) <= 1+r*((3**k+1)//2)
            chain = anc
            for v in removed:
                chain = chain + (v,)
                assert v not in prefix
                prefix[v] = chain
            if X.difference(removed):
                visit(X.difference(removed), chain, history+[paths],
                      old+[(r, Y) for Y in current])
            count['deepest round'] = max(count['deepest round'], r+1)
            count['pieces'] += 1

    visit(set(range(n)), (), [], [])
    assert len(prefix) == n
    actual = sum(w for (u, v), w in E.items()
                 if u not in prefix[v] and v not in prefix[u])
    assert actual == lost
    count['edges'] += len(E)
    count['histories'] += 1


def controls():
    rnd = Random(64)
    count = Counter()
    for n in (5, 9, 17, 32, 51):
        for kind in range(5):
            for k in range(1, 5):
                E = {}
                for i, j in combinations(range(n), 2):
                    if (j == i+1 or (kind == 1 and i == 0)
                            or (kind == 2 and j == 2*i+2)
                            or (kind >= 3 and rnd.random() < 0.13*(kind-2))):
                        E[i, j] = rnd.choice([0, 1, 2, 10, 10**5])
                trial(n, E, k, count)
    assert count['disjoint pairs'] and count['deepest round'] >= 4
    print('weighted histories', dict(count))

    # Arithmetic at the two projections and at the final deletion.
    cases = 0
    for r in range(25):
        for p in range(1, 41):
            lo = (20*r+7)*p-3*(4*r+1)*p
            assert lo >= 2*(4*r+2)*p
            assert p+2*r*(p+1) <= (4*r+1)*p
            cases += 1
    assert (2400-1193)*1192 >= 596*2400
    assert 2*1192 < 2400
    for z in range(1000):
        m = 596*2400*z // (2400-1193)
        assert m <= 1192*z
    print('projection inequalities', cases, 'final integer bounds', 1000)


if __name__ == '__main__':
    assert __debug__
    controls()
