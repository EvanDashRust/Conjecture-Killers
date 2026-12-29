"""Finite controls for weighted_rail_cut, narrow_power_service and strict_third_gap."""
from functools import lru_cache
from itertools import combinations, product
from random import Random


def geometry():
    # Units of 1/100. Arbitrary positive rail gaps and rung prices.
    rng = Random(711)
    ntests = nrep = 0
    for n in range(1, 7):
        for j in product(range(5), repeat=n):
            ntests += 1
            nrep += int(len(set(j)) < n)
            x, y, a, c = 0, 0, [], []
            for _ in range(n):
                x += rng.randint(100, 360)
                a.append(x)
            x += rng.randint(100, 360)
            for _ in range(5):
                y += rng.randint(100, 360)
                c.append(y)
            y += rng.randint(100, 360)
            b = [c[q] for q in j]
            t = [rng.randint(50, 180) for _ in range(n)]

            def switches(i, k, d, cost):
                yield cost + (x if d == 1 else y)
                for h in range(i, n):
                    if b[h] > k:
                        yield from switches(h+1, b[h], -d,
                                            cost+t[h]+d*(a[h]-b[h]))

            B = max(max(switches(0, 0, d, 0)) for d in (-1, 1))
            S = 2*B-x-y
            assert 100*n <= 5*S
            live = list(range(n))
            windows = []
            while True:
                inv = [(a[k]-a[i]+b[i]-b[k], i, k)
                       for i,k in combinations(live, 2) if b[i] >= b[k]]
                if not inv:
                    break
                size, i, k = max(inv)
                windows.append((i, k, size))
                live = [h for h in live if a[h] < a[i]-size or a[h] > a[k]+size]
            assert sum(z for _,_,z in windows) <= S
            for (i,k,_), (u,v,_) in combinations(sorted(windows), 2):
                assert k < u and b[i] < b[v]
            assert 100*len(live) <= S
    print("repeated-end lists", ntests, "of which repeated", nrep)


def submasks(s):
    k = s
    while k:
        yield k
        k = (k-1)&s
    yield 0


def mark_tests(n):
    # Interior labels 1..n-2. A mask may represent different simple
    # paths, which have the same score and the same eligible cuts.
    open_mask = (1 << (n-1))-2
    edges = [e for e in combinations(range(n), 2) if e != (0,n-1)]
    ngraphs = ntests = npairs = ncuts = nbon = 0
    for g in range(1 << len(edges)):
        adj = [0]*n
        for k,(u,v) in enumerate(edges):
            if (g >> k) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        if min(adj[0].bit_count(), adj[-1].bit_count()) < 2:
            continue

        @lru_cache(None)
        def neighbors(s):
            if not s:
                return 0
            u = s.bit_length()-1
            return adj[u] | neighbors(s ^ (1 << u))

        def reach(s, allowed):
            while True:
                z = s | (neighbors(s) & allowed)
                if z == s:
                    return s
                s = z

        if reach(2, open_mask) != open_mask:
            continue

        def paths(u, seen):
            if adj[u] >> (n-1):
                yield seen
            nxt = adj[u] & (open_mask ^ seen)
            while nxt:
                v = nxt.bit_length()-1
                nxt ^= 1 << v
                yield from paths(v, seen | (1 << v))

        routes = set(paths(0, 0))
        pairs = [(a,b) for a in routes for b in routes if a & b == 0]
        if not pairs:
            continue
        ngraphs += 1

        @lru_cache(None)
        def rank(allowed, a, marks):
            # Vertex Menger with terminal deletions and trivial paths.
            best = min(a.bit_count(), marks.bit_count())
            for cut in submasks(allowed):
                k = cut.bit_count()
                if k >= best:
                    continue
                remain = allowed ^ cut
                if not (reach(a & remain, remain) & marks):
                    best = k
            return best

        def score(allowed, a, marks):
            return 100*(1+a.bit_count()) + rank(allowed, a, marks)

        for marks in submasks(open_mask):
            ntests += 1
            scores = {a:score(open_mask, a, marks) for a in routes}
            M = max(scores.values())
            optimum = max(scores[a]+scores[b] for a,b in pairs)
            for a,b in pairs:
                npairs += 1
                y = scores[b]
                x = scores[a]
                child = open_mask ^ b
                fresh = neighbors(b) & child
                m = rank(child, a, fresh)
                assert m > 0
                assert 100*m <= 6*(2*M-x-y)
                if x+y != optimum or x > y:
                    continue
                ncuts += 1
                new_d = (fresh | marks) & child
                Mnew = max(score(child, c, new_d) for c in routes if not c & b)
                if Mnew > x:
                    nbon += 1
                assert 100*(M-Mnew) >= 88*(M-x)
                assert M-Mnew >= 5
    print("order", n, "graphs", ngraphs, "markings", ntests,
          "ordered pairs", npairs, "max cuts", ncuts, "score raises", nbon)


def powers():
    pw = [1 << s for s in range(1, 11)]
    ntest = 0
    for l,h in combinations(pw, 2):
        for a,c in product(pw, repeat=2):
            if l <= a or h <= c:
                continue
            x,y = l-a,h-c
            ntest += 1
            assert 2*y >= 3*x or y == l
    ntest2 = 0
    for sp in pw:
        for a,c in product([1]+pw, repeat=2):
            if 2*max(a,c) >= sp:
                continue
            for k in range(1, 2*sp+1):
                ntest2 += 1
                images = {a,sp-a,k+c,k+sp-c}
                assert len(images) >= 3
    print("double-conflict controls", ntest, "two-image controls", ntest2)


if __name__ == "__main__":
    geometry()
    for order in range(4, 7):
        mark_tests(order)
    powers()
