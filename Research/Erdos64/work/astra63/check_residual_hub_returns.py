"""Finite controls on the two different folds at a repeated hub."""
from itertools import product, combinations
from collections import Counter
import networkx as nx


def costs(adj, source, sink, banned=None):
    out = set()
    def work(u, used, d):
        if u == sink:
            out.add(d)
            return
        for v in adj[u]-used:
            if banned is None or {u,v} != set(banned):
                work(v, used | {v}, d+1)
    work(source, {source}, 0)
    return out


def safe(adj):
    # Only cycles of length four or eight can be dyadic here.
    for u in adj:
        for v,w in combinations(adj[u], 2):
            if (adj[v] & adj[w])-{u}:
                return False
    if len(adj) == 8:
        def cycle(u, used):
            if len(used) == 8:
                return 0 in adj[u]
            return any(cycle(v, used | {v}) for v in adj[u]-used)
        return not cycle(0, {0})
    return True


def drop(adj, x):
    return {v: a-{x} for v,a in adj.items() if v != x}


def replay():
    cases = Counter()
    for w in nx.graph_atlas_g():
        n = len(w)
        if not 1 <= n <= 5 or not nx.is_connected(w):
            continue
        a, b, y = n, n+1, n+2
        for ass in product(range(3), repeat=n):
            if 1 not in ass or 2 not in ass:
                continue
            req = [3-w.degree(v)-(ass[v] != 0) for v in range(n)]
            if max(req)>1:
                continue
            for mask in range(1 << n):
                if any(req[v]==1 and not (mask >> v & 1) for v in range(n)):
                    continue
                adj = {v: set(w[v]) if v < n else set() for v in range(n+3)}
                for v,i in enumerate(ass):
                    if i:
                        adj[v].add(n+i-1)
                        adj[n+i-1].add(v)
                    if mask >> v & 1:
                        adj[v].add(y)
                        adj[y].add(v)
                if not safe(adj):
                    continue
                via = costs(drop(adj, y), a, b)
                if via & {2, 4, 8}:
                    continue
                marked = {(v,u) for v in [a,b,y] for u in adj[v]}
                extra = costs(adj, a, b) & {4, 8}
                if extra:
                    cases['through_hub'] += 1
                    assert len(adj[y]) >= 2
                    for ban in marked:
                        assert any(costs(drop(adj, other), x, y, ban) & {2,4,8}
                                   for x,other in [(a,b),(b,a)])
                        cases['one_omission'] += 1
                else:
                    cases['safe_first_fold'] += 1
                    assert len(adj[a]) == len(adj[b]) == 1
                    assert 1 <= len(adj[y]) <= 2
                    if len(via) == 1:
                        assert via == {3}
                        assert all(costs(drop(adj, other), x, y) & {2,4,8}
                                   for x,other in [(a,b),(b,a)])
                        cases['exact'] += 1
                    else:
                        assert any(p+1 in via or p+2 in via for p in via)
    assert cases['through_hub'] and cases['one_omission']
    print('through five internal sites', sorted(cases.items()))


def images():
    trials = 0
    for r in range(1,30):
        for p,q in product((1,2,4,8,16,32), repeat=2):
            assert len({p, r+q, 256-p, 256+r-q}) >= 3
            trials += 1
    print('image multiplicity trials', trials)


if __name__ == '__main__':
    replay()
    images()
