"""Finite controls for gap_isolation.md. The asymptotic inputs are not tested."""
import itertools
import collections

def connected(adj, omit=-1):
    seen = {next(i for i in range(len(adj)) if i != omit)}
    while True:
        new = seen | {j for i in seen for j in adj[i] if j != omit}
        if seen == new:
            return len(seen) + (omit >= 0) == len(adj)
        seen = new

def paths(adj, s, t):
    def visit(path):
        if path[-1] == t:
            yield tuple(path)
            return
        for w in adj[path[-1]]:
            if w not in path:
                yield from visit(path + [w])
    yield from visit([s])

def all_cycles(adj):
    return {frozenset(tuple(sorted(e)) for e in zip(p, p[1:]+p[:1]))
            for x in range(len(adj)) for y in adj[x] if y > x
            for p in paths(adj, x, y) if len(p) > 2}

counts = collections.Counter()
for n in range(3, 6):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        adj = [set() for _ in range(n)]
        for k,(i,j) in enumerate(pairs):
            if mask >> k & 1:
                adj[i].add(j)
                adj[j].add(i)
        if min(map(len, adj)) < 2 or not all(connected(adj,i) for i in range(n)):
            continue
        counts['two-connected hosts'] += 1
        cycles = all_cycles(adj)
        for x,y in pairs:
            for bits in range(1, 1 << n):
                U = {i for i in range(n) if bits >> i & 1}
                if U & {x,y} or {j for i in U for j in adj[i] if j not in U} != {x,y}:
                    continue
                if not (adj[x] - U):
                    continue
                split = [set(neighbors) for neighbors in adj] + [set()]
                for w in adj[x] & U:
                    split[x].remove(w)
                    split[w].remove(x)
                    split[w].add(n)
                    split[n].add(w)
                assert connected(split)
                rep = lambda w: x if w == n else w
                for cyc in all_cycles(split):
                    mapped = frozenset(tuple(sorted((rep(i),rep(j)))) for i,j in cyc)
                    assert mapped in cycles and len(mapped) == len(cyc)
                for p in paths(split,n,x):
                    assert y in p and set(p[1:p.index(y)]) <= U
                    mapped = frozenset(tuple(sorted((rep(i),rep(j)))) for i,j in zip(p,p[1:]))
                    assert mapped in cycles and len(mapped) == len(p)-1
                    counts['split pole closures'] += 1
                counts['two-contact splits'] += 1
        for s,t in pairs:
            ps = list(paths(adj,s,t))
            lengths = {len(p)-1 for p in ps}
            for p in ps:
                b = len(p)-1
                a = max((i for i in lengths if i < b), default=None)
                if a is None:
                    continue
                for i,j in itertools.combinations(range(len(p)),2):
                    for r in paths(adj,p[i],p[j]):
                        if set(r[1:-1]) & set(p):
                            continue
                        saving = j-i-(len(r)-1)
                        assert saving <= 0 or saving >= b-a
                        if saving > 0:
                            assert i <= a and j >= b-a
                        counts['ear inequalities'] += 1

# Check every possible contact order for the bounded-region argument.
# Positions 0..n-1 are all the original P hits in the ambient graph.
for n in range(2,9):
    for u,v in itertools.combinations(range(n),2):
        for perm in itertools.permutations([i for i in range(n) if i not in (u,v)]):
            order = (u,)+perm+(v,)
            exterior = [k for k,x in enumerate(order) if x <= u or x >= v]
            for l,r in zip(exterior,exterior[1:]):
                a,b = sorted([order[l],order[r]])
                inside = order[l+1:r]
                if a <= u and v <= b:
                    assert all(a < i < b for i in inside)
                    counts['path insertions'] += 1
                else:
                    assert all(not a <= i <= b for i in inside)
                    counts['cycle closures'] += 1
print("gap_isolation finite controls passed")
for k,v in sorted(counts.items()):
    print(f"{k} = {v}")
