"""Check a split-network proof against all linkages of small labelled graphs."""
from itertools import combinations, product


def links(n, edges):
    def path(u, v, used):
        if u == v:
            yield (u,)
            return
        for i in range(n):
            if i not in used and (i == v or i >= 4) and tuple(sorted((u, i))) in edges:
                for tail in path(i, v, used | {i}):
                    yield (u,) + tail
    for i in (2, 3):
        for p in path(0, i, {0}):
            for q in path(1, 5-i, set(p) | {1}):
                yield p, q


def arcs(path):
    return list(zip(path, path[1:]))


def check(n, el, pairs, wt):
    di = [(x, y) for a, b in el for x, y in ((a, b), (b, a))
          if x not in (2, 3) and y not in (0, 1)]
    costs = {(i, j): wt[tuple(sorted((i, j)))] for i, j in di}
    pl = []
    for p, q in pairs:
        edges = arcs(p)+arcs(q)
        pl.append((sum(costs[e] for e in edges), edges))
    m, chosen = min(pl)
    D = max(pl)[0]-m
    interior = set(range(4, n))
    used = {x for x, y in chosen} & interior
    def out(x):
        return n+x if x >= 4 else x
    residual = [(out(x), y, costs[x, y]) for x, y in di]
    residual += [(y, out(x), -costs[x, y]) for x, y in chosen]
    for x in interior:
        residual.append((out(x), x, 0) if x in used else (x, out(x), 0))
    phi = [0]*(2*n)
    for _ in range(2*n):
        for a, b, c in residual:
            phi[b] = min(phi[b], phi[a]+c)
    assert all(phi[b] <= phi[a]+c for a, b, c in residual)
    lam = [max(0, phi[out(i)]-phi[i]) for i in range(n)]
    assert sum(lam) <= 3*D
    assert phi[2]+phi[3]-phi[0]-phi[1] == m+sum(lam)
    slack = {(a, b): c+lam[a]+phi[a]-phi[b] for (a, b), c in costs.items()}
    assert min(slack.values()) >= 0
    for (price, edges), (p, q) in zip(pl, pairs):
        unused = interior-set(p)-set(q)
        assert sum(slack[e] for e in edges)+sum(lam[x] for x in unused) == price-m
        for rail in (p, q):
            for i, j in combinations(range(len(rail)), 2):
                l = sum(costs[e] for e in arcs(rail[i:j+1]))
                assert -D <= phi[rail[j]] - phi[rail[i]] - l <= 3*D
    dist = [[0 if i == j else 10000 for j in range(n)] for i in range(n)]
    for a, b in el:
        dist[a][b] = dist[b][a] = wt[a, b]
    for k, i, j in product(range(n), repeat=3):
        dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])
    assert all(abs(phi[i]-phi[j]) <= dist[i][j]+7*D for i, j in combinations(range(n), 2))
    return int(sum(lam) > 0)


def connected(n, edges):
    if any(sum(x in e for e in edges) < 3 for x in range(n)):
        return False
    for r in combinations(range(n), 2):
        keep = set(range(n))-set(r)
        seen = {min(keep)}
        while True:
            new = keep & {v for u in seen for v in keep if tuple(sorted((u, v))) in edges}
            if not new-seen:
                break
            seen.update(new)
        if seen != keep:
            return False
    return True


def main():
    for n in (4, 5, 6):
        eg = {(0, 1), (2, 3)}
        pool = sorted(set(combinations(range(n), 2))-eg)
        valid = tests = routes = positive = 0
        for mask in range(1 << len(pool)):
            el = {x for j, x in enumerate(pool) if mask >> j & 1}
            if not connected(n, el | eg):
                continue
            pairs = list(links(n, el))
            covered = {tuple(sorted(e)) for ps in pairs for r in ps for e in arcs(r)}
            if any(a < 4 and (a, b) not in covered for a, b in el):
                continue
            assert pairs
            valid += 1
            routes += len(pairs)
            missed = {frozenset(set(range(n))-set(p)-set(q)) for p, q in pairs}
            # Check the omission bound with three equally likely linkages.
            assert any(len(a|b|c) == n-4 for a, b, c in product(missed, repeat=3))
            for k in (1, 2, 3, 5):
                w = {(a, b): 1 if k == 1 else ((a+1)*5+7*b+mask) % k for a, b in el}
                positive += check(n, el, pairs, w)
                tests += 1
        print("n", n, "hosts", valid, "linkages", routes, "weighted tests", tests, "positive tolls", positive)


if __name__ == "__main__":
    main()
