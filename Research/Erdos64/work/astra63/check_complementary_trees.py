"""Finite controls for ComplementaryTreeTransfer.md. Standard Python only."""
from itertools import product
from random import Random


def tree(n, word):
    adjacency = [set() for _ in range(n)]
    degree = [1] * n
    for x in word:
        degree[x] += 1
    for x in word:
        y = next(i for i in range(n) if degree[i] == 1)
        adjacency[x].add(y)
        adjacency[y].add(x)
        degree[x] -= 1
        degree[y] -= 1
    i, j = [i for i in range(n) if degree[i] == 1]
    adjacency[i].add(j)
    adjacency[j].add(i)
    return adjacency


def partition(adjacency, tokens):
    n = len(adjacency)
    if len(tokens) < 2:
        return []
    if n == 2:
        return [set(tokens)]
    root = next(i for i, ns in enumerate(adjacency) if len(ns) > 1)
    groups = []

    def visit(v, parent):
        if v in tokens:
            return {v}
        paths = [visit(w, v) for w in adjacency[v] if w != parent]
        paths = [p for p in paths if p]
        if len(paths) >= 2:
            assert len(paths) <= 3
            groups.append(set.union({v}, *paths))
            return set()
        return set() if not paths else paths[0] | {v}

    visit(root, -1)
    left = tokens - set().union(*groups)
    if left:
        assert len(left) == 1
        x, = left
        paths = {x: {x}}
        queue = [x]
        for v in queue:
            hit = next((g for g in groups if v in g), None)
            if hit is not None:
                hit |= paths[v]
                break
            for w in adjacency[v]:
                if w not in paths:
                    paths[w] = paths[v] | {w}
                    queue.append(w)
        else:
            raise AssertionError("missing nearest pair path")
    return groups


def exhaustive():
    trials = triple = 0
    for n in range(2, 8):
        for word in product(range(n), repeat=n-2):
            if any(word.count(v) > 2 for v in set(word)):
                continue
            adj = tree(n, word)
            leaves = [i for i, ns in enumerate(adj) if len(ns) == 1]
            for mask in range(1 << len(leaves)):
                tokens = {v for j, v in enumerate(leaves) if (mask >> j) & 1}
                if len(tokens) < 2:
                    continue
                groups = partition(adj, tokens)
                assert sum(map(len, groups)) == len(set().union(*groups))
                assert set().union(*groups) >= tokens
                for g in groups:
                    assert len(g & tokens) in (2, 3)
                    assert sum(len(adj[v] & g) for v in g) == 2 * (len(g)-1)
                    triple += len(g & tokens) == 3
                trials += 1
    return trials, triple


def hypergraph():
    rng = Random(41164)
    tests = 0
    for _ in range(2400):
        n = rng.randint(4, 40)
        groups = [set(rng.sample(range(n), rng.choice([2, 3])))
                  for _ in range(rng.randint(n, 5*n))]
        val = sum(len(e)-1 for e in groups)
        assert 2*val >= sum(len(e) for e in groups)
        for x in rng.sample(range(n), n):
            degree = sum(x in e and len(e) >= 2 for e in groups)
            for e in groups:
                e.discard(x)
            new = sum(max(0, len(e)-1) for e in groups)
            assert new == val - degree
            val = new
            tests += 1
    return tests


if __name__ == "__main__":
    assert __debug__
    print("subcubic trees with token choices, triples", exhaustive())
    print("incidence-potential deletions", hypergraph())
