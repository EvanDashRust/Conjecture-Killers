"""Direct small controls for double_cover.md. Python 3.10+, standard library."""
from collections import Counter, deque
from itertools import combinations, permutations
from random import Random


def graph(vertices, edges):
    G = {v: set() for v in vertices}
    for i, j in edges:
        assert i != j
        G[i].add(j)
        G[j].add(i)
    return G


def cycle_list(G):
    def extend(path):
        for j in G[path[-1]]:
            if j == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            if j > path[0] and j not in path:
                yield from extend(path+(j,))
    for i in G:
        yield from extend((i,))


def distance(G, A, B):
    seen = set(A)
    queue = deque((v, 0) for v in A)
    while queue:
        x, d = queue.popleft()
        if x in B:
            return d
        for y in G[x]-seen:
            queue.append((y, d+1))
            seen.add(y)
    raise AssertionError('unreachable')


def projected(C, stats):
    m = len(C)
    assert len(set(C[::2])) == len(set(C[1::2])) == m//2
    assert m >= 8 and m & (m-1) == 0
    R = set(C[::2]) & set(C[1::2])
    assert R
    E = Counter(tuple(sorted(e)) for e in zip(C, C[1:]+C[:1]))
    assert max(E.values()) <= 2
    G = graph(set(C), E)
    odd = [K for K in cycle_list(G) if len(K) % 2]
    assert len(odd) >= 2
    assert min(len(A)+len(B)+2*distance(G, A, B)
               for A, B in combinations(odd, 2)) <= m
    for z in set.intersection(*map(set, odd)):
        assert z in R
        i, j = [p for p in range(m) if C[p] == z]
        assert len(set(C[i:j])) == j-i
        assert len(set(C[j:]+C[:i])) == m-j+i
        assert {(j-i) % 4, (m-j+i) % 4} == {1, 3}
        stats['one-site tests'] += 1
    if max(map(len, G.values())) <= 3:
        twice = graph(set(C), (e for e in E if E[e] == 2))
        once = graph(set(C), (e for e in E if E[e] == 1))
        assert len(R) >= 2 and R == {i for i in G if twice[i]}
        assert all(len(twice[v]) <= 2 and len(once[v]) in (0, 2) for v in G)
        assert not list(cycle_list(twice))
        stats['subcubic'] += 1
    stats[m] += 1
    return sorted(set(map(len, odd)))


def walks():
    # All length-eight simple cycles in the double cover of K6,
    # anchoring the smallest column and fixing the direction.
    stats = Counter()
    orders = list(permutations(range(6), 4))
    for A in orders:
        if A[0] != min(A):
            continue
        for B in orders:
            if B[0] < B[-1] and all(B[i] not in (A[i], A[(i+1) % 4]) for i in range(4)):
                projected(tuple(x for z in zip(A, B) for x in z), stats)
    # A deterministic longer sample, no assumption of cubicity.
    rng = Random(64)
    for _ in range(200):
        while True:
            A = rng.sample(range(14), 8)
            B = rng.sample(range(14), 8)
            if all(B[i] not in (A[i], A[(i+1) % 8]) for i in range(8)):
                break
        projected(tuple(x for z in zip(A, B) for x in z), stats)
    print('noninjective simple cover cycles', sorted(stats.items(), key=str))


def columns(G, U, stats):
    N = set.union(*(G[i] for i in U))
    assert all(len(G[i]) == 3 for i in U)
    C = {i: sum(1 << v for v in G[i]) for i in U}
    F = {i: G[i] & U for i in U}
    if list(cycle_list(F)):
        return
    span = {0}
    for i in U:
        span |= {x ^ C[i] for x in span}
    assert len(span) == 1 << len(U)
    label = {i: min(y ^ (1 << i) for y in span) for i in N}
    assert all(label.values())
    count = Counter(label.values())
    assert max(count.values()) <= 2
    for i, j in combinations(N, 2):
        if label[i] == label[j]:
            assert i in U and j in U and distance(F, {i}, {j}) >= 3
            stats['double labels'] += 1
    long_nodes = {x for v in U for x in U
                  if x != v and reachable(F, v, x) and distance(F, {v}, {x}) >= 3}
    c = sum(any(reachable(F, v, w) for w in long_nodes) for v in U)
    assert 1+len(N)-c//2 <= 1 << (len(N)-len(U))
    stats['forests'] += 1
    return label


def reachable(G, a, b):
    seen = {a}
    todo = {a}
    while todo:
        v = todo.pop()
        todo.update(G[v]-seen)
        seen.update(G[v])
    return b in seen


def labelled():
    stats = Counter()
    E = list(combinations(range(6), 2))
    for mask in range(1 << len(E)):
        G = graph(range(6), (e for i, e in enumerate(E) if mask >> i & 1))
        if max(map(len, G.values())) > 3 or any(len(C) == 4 for C in cycle_list(G)):
            continue
        stats['graphs'] += 1
        sites = [i for i in G if len(G[i]) == 3]
        for r in range(1, len(sites)+1):
            for U in combinations(sites, r):
                columns(G, set(U), stats)
    print('labelled order six', sorted(stats.items()))


def controls():
    for f, E in enumerate((
        [(0, 1), (1, 2), (2, 0), (0, 4), (1, 5), (2, 6),
         (3, 4), (3, 5), (3, 6)],
        [(0, 1), (1, 2), (2, 3), (0, 4), (1, 4), (2, 5), (3, 5),
         (0, 6), (3, 6)],
    )):
        G = graph(range(7), E)
        sizes = sorted(set(map(len, cycle_list(G))))
        assert all(k & (k-1) for k in sizes)
        U = set(range(4))
        stats = Counter()
        label = columns(G, U, stats)
        if f:
            assert label[0] == label[3]
        B = {tuple(sorted(G[i] & U)): i for i in G if len(G[i] & U) == 2}
        K = graph(U, B)
        assert len(B) == 6-f
        seen = 0
        for C in cycle_list(K):
            if len(C) == 4:
                P = tuple(x for a, b in zip(C, C[1:]+C[:1]) for x in (a, B[tuple(sorted((a, b)))]))
                projected(P, stats)
                seen += 1
        assert seen == 3-2*f
        print('physical lengths', sizes, 'projection squares', seen,
              'double labels', stats['double labels'])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    walks()
    controls()
    labelled()
