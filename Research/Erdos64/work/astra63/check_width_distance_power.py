"""Exhaustive small checks of the two layouts and the ear-deletion rule."""
from itertools import combinations, product


def layouts(n):
    counts = [0, 0, 0, 0]
    P = list(range(n))
    for a, b, c, d in combinations(range(n), 4):
        for i, j, y, z, order, flip in [
            (c, d, a, b, P[:a+1] + P[b:c+1][::-1] + P[d:], 0),
            (a, b, c, d, P[:a+1] + P[b:c+1][::-1] + P[d:], 1),
            (b, c, a, d, P[:a+1] + P[b:c+1] + P[d:], 2)
        ]:
            for k, l in product((1, 3, 7), (1, 4, 6)):
                routes = {(i, y): [i]+list(range(n, n+k-1))+[y],
                          (j, z): [j]+list(range(n+k, n+k+l-1))+[z]}
                r = [0]
                used = []
                for x, v in zip(order, order[1:]):
                    if (x, v) in routes:
                        used.append((x,v))
                        r.extend(routes[x,v][1:])
                    elif (v, x) in routes:
                        used.append((v,x))
                        r.extend(routes[v,x][::-1][1:])
                    else:
                        assert abs(x-v) == 1
                        r.append(v)
                assert set(used) == set(routes) and len(used) == 2
                assert r[-1] == n-1 and len(r) == len(set(r))
                assert len(r) == len(order)+k+l-2
                counts[flip] += 1
    for i,j in combinations(P,2):
        for k,l in product((1, 3, 7), (1, 4, 6)):
            # The single shared exterior label is vertex n.
            r = P[:i+1] + list(range(n+1,n+k)) + [n] + list(range(n+k,n+k+l-1)) + P[j:]
            assert len(r) == len(set(r)) == n-(j-i)+k+l
            assert r[0] == 0 and r[-1] == n-1
            counts[3] += 1
    return counts


def check_cuts(n):
    # P=0..3 is geodesic. Test arbitrary additional edges on n sites.
    candidates = [e for e in combinations(range(n), 2) if e[1] >= 4]
    count = cuts = 0
    for word in range(1<<len(candidates)):
        adj = [set() for _ in range(n)]
        for x,y in [(0,1),(1,2),(2,3)]+[e for k,e in enumerate(candidates) if word>>k&1]:
            adj[x].add(y)
            adj[y].add(x)
        f = {0:0}
        q = [0]
        for u in q:
            for v in adj[u]:
                if v not in f:
                    f[v] = f[u]+1
                    q.append(v)
        if len(f) != n or f[3] != 3:
            continue
        count += 1
        edges = [(i,j) for i,j in candidates if j in adj[i] and
                 i not in {2,3} and max(f[i], f[j]) >= 2]
        label = {e:1<<k for k,e in enumerate(edges)}
        paths = []

        def visit(x, used, w):
            if x == 1:
                assert bool(w) == any(f[v]>=2 for v in used)
                if w:
                    paths.append(used)
                return
            for v in adj[x] - used - {2,3}:
                visit(v, used | {v}, w ^ label.get(tuple(sorted((x,v))), 0))
        visit(0, {0}, 0)
        cuts += bool(paths)
    return count, cuts


if __name__ == "__main__":
    print("three occupied layouts, exterior layout", layouts(14))
    print("geodesic graphs, distant returns", check_cuts(7))
