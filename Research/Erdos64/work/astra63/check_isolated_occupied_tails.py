"""No library dependencies. Exhaust the gate tests with up to four inner sites."""
from itertools import combinations, product
from collections import Counter


def linked(adj, mask):
    reached = mask & -mask
    old = 0
    while reached != old:
        old = reached
        pool = reached
        while pool:
            bit = pool & -pool
            reached |= adj[bit.bit_length()-1] & mask
            pool ^= bit
    return reached == mask


def interiors(adj, n, gate_mask, s_mask):
    # All simple gate-to-s paths using the actual inner graph.
    cover = set()
    def visit(i, visited, trail):
        if (1 << i) & s_mask:
            cover.update(trail)
            cover.add((i, n+1))
        nb = adj[i] & ~visited
        while nb:
            bit = nb & -nb
            nb ^= bit
            j = bit.bit_length()-1
            visit(j, visited | bit, trail + [(min(i,j), max(i,j))])
    for i in range(n):
        if gate_mask & (1 << i):
            visit(i, 1 << i, [(i,n)])
    return cover


def control(n):
    stats = Counter()
    inner = (1 << n)-1
    all_sites = (1 << (n+3))-1
    ext = all_sites ^ inner
    candidates = list(combinations(range(n),2))
    for chosen in product([0,1], repeat=len(candidates)):
        edges = {e for e, take in zip(candidates, chosen) if take}
        adj = [0]*n
        for u,v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        if not linked(adj, inner):
            continue
        for g,s in product(range(1,inner+1),repeat=2):
            ports = g | s
            if any(not linked([a | (((ports >> j) & 1) << n) for j,a in enumerate(adj)] + [ports],
                              (inner | (1 << n)) ^ (1 << u)) for u in range(n)):
                continue
            real = edges | {(j,n) for j in range(n) if g & (1 << j)}
            real |= {(j,n+1) for j in range(n) if s & (1 << j)}
            assert interiors(adj,n,g,s) == real
            stats["edge coverage"] += 1
            if n < 2 or g.bit_count() > 2 or s.bit_count() != 1:
                continue
            for y in [1 << j for j in range(n)]:
                # Add a triangle on the three outside sites only for the cut test.
                full = adj + [ext | g, ext | s, ext | y]
                for k,mask in enumerate((g,s,y)):
                    for j in range(n):
                        if (1 << j) & mask:
                            full[j] |= 1 << (n+k)
                if not all(linked(full, all_sites ^ (1 << a) ^ (1 << b))
                           for a,b in combinations(range(n+3),2)):
                    continue
                assert s != y
                if g.bit_count() == 1:
                    assert g != s and g != y
                    first = g.bit_length()-1
                    degrees = [a.bit_count() for a in adj]
                    stats["pruned"] += 1
                else:
                    first = n
                    degrees = [a.bit_count()+((g>>j)&1) for j,a in enumerate(adj)] + [2]
                    stats["retained"] += 1
                second = s.bit_length()-1
                assert first != second and min(degrees) >= 2
                assert all(d >= 3 or j in (first, second, y.bit_length()-1)
                           for j,d in enumerate(degrees))
    return stats


total = Counter()
for n in range(1,5):
    result = control(n)
    print(n, sorted(result.items()))
    total.update(result)
print("Total", sorted(total.items()))
assert min(total[k] for k in ("pruned","retained","edge coverage")) > 0
