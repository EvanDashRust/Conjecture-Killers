"""Check the finite block reduction on true networks with labelled bags.
No dyadic avoidance, rank comparison, or asymptotic bound is tested.
"""
from collections import Counter, defaultdict, deque
from itertools import count
from random import Random

rng = Random(520031)
totals = Counter()


def tag(a, b):
    return (min(a, b), max(a, b))


def adjacency(edge_set):
    out = defaultdict(list)
    for x, y in edge_set:
        out[x].append(y)
        out[y].append(x)
    return out


def bfs(edge_set, x, y):
    N = adjacency(edge_set)
    q = deque([[x]])
    seen = {x}
    while q:
        path = q.popleft()
        for v in N[path[-1]]:
            if v == y:
                return path + [v]
            if v not in seen:
                q.append(path + [v])
                seen.add(v)
    raise ValueError("missing replacement")


def samples(G, x, y, k):
    for _ in range(k):
        N = {v: rng.sample(lst, len(lst)) for v, lst in G.items()}
        seen = {x}
        stack = [x]
        while stack[-1] != y:
            v = stack[-1]
            while N[v] and N[v][-1] in seen:
                N[v].pop()
            if not N[v]:
                stack.pop()
                continue
            stack.append(N[v].pop())
            seen.add(stack[-1])
        yield stack


def cycles(G):
    def visit(p):
        for v in G[p[-1]]:
            if v == p[0] and len(p) >= 3 and p[-1] > p[1]:
                yield p
            elif v > p[0] and v not in p:
                yield from visit(p + [v])
    for v in G:
        yield from visit([v])


def verify(seq):
    fresh = count()
    previous = None
    bags = []
    cuts = []
    owner = {}

    for i, kind in enumerate(seq):
        if kind == "B":
            assert previous and i < len(seq) - 1
            V = list(previous)
            all_ = [tag(*V)]
            new = previous
            edges = list(all_)
        else:
            r = rng.randint(3, 7)
            V = list(previous or ())
            V.extend(next(fresh) for _ in range(r - len(V)))
            all_ = [tag(V[k-1], V[k]) for k in range(r)]
            if kind == "R":
                hub = next(fresh)
                all_ += [tag(v, hub) for v in V]
                V.append(hub)
            edges = [e for e in all_ if e != previous]
            new = edges.pop(rng.randrange(len(edges))) if i < len(seq) - 1 else None
        if i == 0:
            start = min(set(V) - set(new or ()))
        if i == len(seq) - 1:
            finish = max(set(V) - set(previous or ()) - {start})
        if new:
            cuts.append(new)
        routes = {}
        real = set()
        for x, y in edges:
            p = [x] + [next(fresh) for _ in range(rng.randrange(4))] + [y]
            routes[x,y] = p
            for u, v in zip(p, p[1:]):
                uv = tag(u, v)
                assert uv not in owner
                real.add(uv)
                owner[uv] = i
        cyc = list(cycles(adjacency(all_))) if kind != "B" else None
        bags.append((set(V), previous, new, real, routes, cyc))
        previous = new

    F = adjacency(owner)
    count_z = sum(len(vs) < 3 for vs in F.values())
    assert len(bags) <= 2 * len(set().union(*cuts)) + 1
    totals["stationary"] += sum(p == q for p, q in zip(cuts, cuts[1:]))

    window_size = 0
    window_loss = 0
    for i, (V, prv, nxt, real, routes, cyc) in enumerate(bags):
        a = max(0, i-1)
        b = min(len(seq)-1, i+1)
        if a > 0 and seq[a] == "S":
            a -= 1
        if b+1 < len(seq) and seq[b] == "S":
            b += 1
        window = adjacency([e for e, ix in owner.items() if a <= ix <= b])
        window_loss += sum(len(vs) < 3 for vs in window.values())
        window_size += len(window)
        assert V <= set(window)
        for cut, lo, hi in ((prv, a, i-1), (nxt, i+1, b)):
            if cut is None:
                continue
            side = [e for e, ix in owner.items() if lo <= ix <= hi]
            p = bfs(side, *cut)
            assert not V.intersection(p[1:-1])
            if cut not in routes:
                routes[cut] = p
        if cyc is not None:
            omit = set(V)
            for p in routes.values():
                assert not omit.intersection(p[1:-1])
                omit.update(p[1:-1])
            # All these paths together give a genuine subdivision.
            for cycle in cyc:
                physical_size = sum(len(routes[tag(x,y)])-1
                                    for x,y in zip(cycle, cycle[1:]+cycle[:1]))
                assert 3 <= physical_size <= len(window)
    assert window_size <= 5*len(F) + 2*len(seq)
    assert window_loss <= 5*count_z + 6*len(seq)

    for P in samples(F, start, finish, 10):
        totals["paths"] += 1
        visited = Counter(owner[tag(x,y)] for x,y in zip(P,P[1:]))
        recovered = 0

        for i, (V, prv, nxt, real, routes, cyc) in enumerate(bags):
            hits = [j for j,v in enumerate(P) if v in V]
            weight = {}
            for lo, hi in zip(hits, hits[1:]):
                e = tag(P[lo], P[hi])
                local = [owner[tag(x,y)] for x,y in zip(P[lo:hi], P[lo+1:hi+1])]
                if i in local:
                    assert local.count(i) == len(local)
                    assert len(local) == len(routes[e])-1
                    weight[e] = len(local)
                else:
                    assert e == prv or e == nxt
                    totals["formal_transit"] += 1
            assert sum(weight.values()) == visited[i]
            if cyc is not None:
                covered = max(sum(weight.get(tag(x, y), 0)
                                  for x,y in zip(C, C[1:]+C[:1]))
                              for C in cyc)
            else:
                covered = visited[i]
            assert 5*covered >= 2*visited[i]
            recovered += covered
            totals["local_checks"] += 1
        assert 5*recovered >= 2*(len(P)-1)
    totals["chains"] += 1


for _ in range(375):
    seq = [rng.choice("RS")]
    for j in range(rng.randrange(16)):
        seq.append(rng.choice([x for x in "RSB" if x != seq[-1] or x == "R"]))
    if seq[-1] == "B" or rng.random() < .55:
        seq.append("R")
    verify(seq)

for key in sorted(totals):
    print(key, totals[key])
