"""Finite controls for chord_packing_scale.md. Uses the standard library."""

from itertools import combinations
from math import ceil, log2
from random import Random


class Components:
    def __init__(self, n):
        self.parent = list(range(n))

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        if i == j:
            return False
        self.parent[i] = j
        return True


def rank(n, edges):
    cc = Components(n)
    return sum(not cc.join(i, j) for i, j in edges)


def cycles(n, edges):
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))
    for s in range(n):
        todo = [([s], [])]
        while todo:
            vs, es = todo.pop()
            for y, i in adj[vs[-1]]:
                if y == s and len(vs) >= 3 and vs[1] < vs[-1]:
                    yield vs, es + [i]
                elif y > s and y not in vs:
                    todo.append((vs + [y], es + [i]))


def packing(cycle_vertices):
    unions = {0: 0}
    for row in cycle_vertices:
        bits = sum(1 << i for i in row)
        for used, count in list(unions.items()):
            if bits & used == 0:
                unions[bits | used] = max(unions.get(bits | used, 0), count + 1)
    return max(unions.values())


def test_split(n, edges):
    cs = list(cycles(n, edges))
    q = packing(vs for vs, _ in cs)
    m = len(edges)
    cuts = lifts = inflated = 0
    for L in range(3, n + 1):
        cuts += 1
        cc = Components(2 * m)
        active = set()
        for vs, es in cs:
            if len(es) > L:
                continue
            active.update(es)
            for j, v in enumerate(vs):
                a, b = es[j-1], es[j]
                cc.join(2*a + edges[a].index(v), 2*b + edges[b].index(v))
        split = {i: (cc.root(2*i), cc.root(2*i+1)) for i in active}
        deg = [0] * (2*m)
        for a, b in split.values():
            deg[a] += 1
            deg[b] += 1
        assert 1 not in deg
        high = {i for i, (a,b) in split.items() if min(deg[a], deg[b]) >= 3}
        J = [edges[i] for i in high]
        F = [split[i] for i in high]
        assert rank(2*m, F) <= rank(n, J)
        assert rank(2*m, split.values()) <= rank(n, edges)
        assert rank(2*m, split.values()) <= deg.count(2) + rank(n, J)
        assert packing(vs for vs, _ in cycles(n, J)) <= q
        if packing(vs for vs, _ in cycles(2*m, list(split.values()))) > q:
            inflated += 1
        for vs, es in cs:
            if len(es) <= L and set(es) <= high:
                lifts += 1
                for j, v in enumerate(vs):
                    a, b = es[j-1], es[j]
                    assert split[a][edges[a].index(v)] == split[b][edges[b].index(v)]
        chorded = any(
            len(es) <= 3*L and
            any(i not in es and a in vs and b in vs
                for i, (a,b) in enumerate(edges))
            for vs, es in cs
        )
        if not chorded:
            assert all(len(es) > L for _, es in cycles(n, J))
        for v in range(n):
            old = [i for i, e in enumerate(edges) if v in e]
            clones = {split[i][edges[i].index(v)] for i in old if i in active}
            losses = sum(i not in active for i in old)
            rhs = 2 * len(clones) - 2 + losses
            bc = sum(deg[x] == 2 for x in clones)
            z = max(3-len(old), 0)
            assert bc <= rhs + min(z, 2*int(z > 0))
    return cuts, lifts, inflated


def contraction(n, edges, S, R):
    # Test the actual deletion counts when S is specified in advance.
    forest = [[] for _ in range(n)]
    parts = Components(n)
    boundary = []
    omitted = direct = 0
    for i, j in edges:
        if i in S and j in S:
            direct += 1
        elif i in S or j in S:
            boundary.append((i, j) if i in S else (j, i))
        elif parts.join(i, j):
            forest[i].append(j)
            forest[j].append(i)
        else:
            omitted += 1
    layers = [[] for _ in range(R)]
    seen = set(S)
    for root in range(n):
        if root in seen:
            continue
        seen.add(root)
        queue = [(root, 0)]
        for v, level in queue:
            for w in forest[v]:
                if w in seen:
                    continue
                seen.add(w)
                queue.append((w, level+1))
                layers[(level+1) % R].append((v,w))
    smallest = min(range(R), key=lambda i:len(layers[i]))
    pieces = Components(n)
    for i, layer in enumerate(layers):
        if i != smallest:
            for v, w in layer:
                assert pieces.join(v,w)
    cut = len(layers[smallest])
    assert R*cut <= n
    groups = {}
    for s, v in boundary:
        a = groups.setdefault(pieces.root(v), set())
        assert s not in a
        a.add(s)
    pairs = set()
    for a in groups.values():
        for xy in combinations(sorted(a), 2):
            assert xy not in pairs
            pairs.add(xy)
    price = rank(n, edges)
    assert price <= omitted + cut + direct + sum(len(a)-1 for a in groups.values())
    assert price <= omitted + n/R + len(S)*(len(S)-1)
    return omitted, cut, len(pairs)


def tests():
    rng = Random(934071)
    count = [0,0,0]
    graphs = 0
    for n in range(2,8):
        all_edges = list(combinations(range(n),2))
        masks = (range(1 << len(all_edges)) if n <= 5 else
                 [rng.getrandbits(len(all_edges)) for _ in range(350)])
        for mask in masks:
            edges = [e for i,e in enumerate(all_edges) if mask >> i & 1]
            result = test_split(n, edges)
            count = [a+b for a,b in zip(count,result)]
            graphs += 1
    assert count[1] > 0 and count[2] > 0
    print("Graphs, cutoffs, high-edge short lifts, cutoffs increasing packing",
          graphs, *count)

    # Subdivide every edge of a simple base graph to R*2+1 steps.
    # Its girth is at least 6R+3 > 4R+4. At each base site and for
    # several choices of S, exercise the cuts and quotient rank budget.
    count = [0,0,0]
    trials = 0
    for R in (1,2,3,4,7,11):
        for _ in range(85):
            base = rng.randint(4,16)
            n = base
            edges = []
            for u,v in combinations(range(base),2):
                if rng.random() > .37:
                    continue
                path = [u, *range(n,n+2*R), v]
                n += 2*R
                edges.extend(zip(path,path[1:]))
            rng.shuffle(edges)
            for S in (set(), set(range(base)), set(rng.sample(range(n), n//4))):
                result = contraction(n, edges, S, R)
                count = [a+b for a,b in zip(count,result)]
                trials += 1
    assert all(x > 0 for x in count)
    print("Contractions, feedback edges, depth cuts, charged pairs",trials,*count)

    tests = 0
    for eps in (1, .75, .5, .25, .125, .01, .001, .0001):
        for q in range(1, 1001):
            n = ceil((10800*eps**-3*q*q)**2)
            T = 2*ceil(6*log2(2*n)/eps)+1
            L = ceil(600*log2((q+2)/eps)/eps)
            assert T <= L and 4*ceil(3/eps)+4 <= L
            tests += 1
    print("Numerical cutoff checks",tests)


if __name__ == "__main__":
    tests()
