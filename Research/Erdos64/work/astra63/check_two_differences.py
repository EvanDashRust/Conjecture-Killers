"""Exact incidence certificates for all oriented markers through seven vertices."""
from collections import Counter, defaultdict
from itertools import permutations, combinations, product, combinations_with_replacement


def canonical(adj):
    """Neighbor-degree partition, followed by all within-class permutations."""
    n = len(adj)
    deg = list(map(len,adj))
    cells = defaultdict(list)
    for v in range(n):
        cells[(deg[v],tuple(sorted(deg[u] for u in adj[v])))].append(v)
    blocks = sorted(cells)
    best = None
    for tup in product(*(permutations(cells[key]) for key in blocks)):
        order = tuple(v for row in tup for v in row)
        value = tuple(int(y in adj[x]) for i,x in enumerate(order) for y in order[i+1:])
        if best is None or value < best:
            best = value
    return best


def atlas():
    """All unlabeled graphs by unrestricted one-vertex extensions."""
    examples = [[set()]]
    for n in range(2,8):
        nxt = {}
        for G in examples:
            for mask in range(1 << (n-1)):
                out = [a.copy() for a in G]+[set()]
                for i in range(n-1):
                    if mask >> i & 1:
                        out[i].add(n-1)
                        out[-1].add(i)
                key = canonical(out)
                if key not in nxt:
                    nxt[key] = out
        examples = list(nxt.values())
        assert len(examples) == {2:2,3:4,4:11,5:34,6:156,7:1044}[n]
        if n >= 4:
            yield from examples


def three(adj):
    n = len(adj)
    if min(map(len,adj)) < 3:
        return False
    for a,b in combinations(range(n),2):
        omit = {a,b}
        q = [next(i for i in range(n) if i not in omit)]
        seen = set(q)
        for v in q:
            for u in adj[v] - omit - seen:
                seen.add(u)
                q.append(u)
        if len(seen) != n-2:
            return False
    return True


def marker_data(G, s, t):
    n = len(G)
    edges = [(x,y) for x in range(n) for y in sorted(G[x]) if x<y and {x,y}!={s,t}]
    weights = {frozenset(e):1 << (4*i) for i,e in enumerate(edges)}
    mid = [x for x in range(n) if x not in (s,t)]
    seams = []
    for mask in range(1, (1<<len(mid))-1):
        part = {s}|{x for i,x in enumerate(mid) if mask >> i & 1}
        cut = [i for i,(x,y) in enumerate(edges) if (x in part) != (y in part)]
        if len(cut)==2:
            seams.append(set(cut))
    traversals = {}
    # Permutations enumerate every simple terminal path without the marker.
    for k in range(1,n-1):
        for seq in permutations(mid,k):
            row = (s,)+seq+(t,)
            if all(y in G[x] for x,y in zip(row,row[1:])):
                z = sum(weights[frozenset((x,y))] for x,y in zip(row,row[1:]))
                assert z not in traversals
                traversals[z] = row
    assert set().union(*(set(ids_in_path(w,len(edges))) for w in traversals)) == set(range(len(edges)))
    for v in traversals:
        assert all(sum(v >> (4*i) & 1 for i in cut)==1 for cut in seams)
    excluded = set().union(*seams)
    inside = [i for i, (x,y) in enumerate(edges)
              if x not in (s,t) and y not in (s,t) and i not in excluded]
    return edges, inside, traversals, seams


def ids_in_path(w,m):
    return (i for i in range(m) if w >> (4*i) & 1)


def prove(G, s, t, stats):
    E, inside, arr, cuts = marker_data(G, s, t)
    stats['markers'] += 1
    stats['paths'] += len(arr)
    stats['proper_seams'] += len(cuts)
    stats['markers_with_seam'] += int(bool(cuts))
    # A single coordinate sum, constant on all paths, annihilates
    # every path difference. These obstructions cover the complement.
    stars = [{i for i,e in enumerate(E) if root in e} for root in (s,t)]
    for star in stars:
        assert all(sum(w >> (4*i) & 1 for i in star)==1 for w in arr)
    assert set(inside).isdisjoint(set.union(*stars,*cuts))
    assert set(inside) | set.union(*stars,*cuts) == set(range(len(E)))
    stats['terminal_links'] += len(set.union(*stars))
    stats['other_seam_links'] += len(set(range(len(E))) - set(inside) - set.union(*stars))
    # Each coordinate is in 0..2 on either side of the raw pair sums.
    # Adding 2*e takes it to at most 4, so base sixteen is exact.
    pairs = {p+q:(p,q) for p,q in combinations_with_replacement(arr,2)}
    for i in inside:
        shift = 2 << (4*i)
        z = next((z for z in pairs if z + shift in pairs), None)
        assert z is not None, (s,t,E,i)
        # Decode the selected paths and audit via actual edge counts,
        # independent of the integer encoding of incidence vectors.
        counts = Counter()
        for sign, row in ((1,pairs[z+shift]),(-1,pairs[z])):
            for path in row:
                route = arr[path]
                assert route[0]==s and route[-1]==t and len(route)==len(set(route))
                for x,y in zip(route,route[1:]):
                    u,v = sorted((x,y))
                    assert v in G[u] and {u,v} != {s,t}
                    counts[u,v] += sign
        assert counts[E[i]] == 2
        assert all(e == E[i] or counts[e] == 0 for e in counts)
        stats['certificates'] += 1
        stats['certificates_with_seam'] += int(bool(cuts))


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    stats = {n:Counter() for n in range(4,8)}
    for G in atlas():
        n = len(G)
        stats[n]['graphs'] += 1
        if three(G):
            stats[n]['three_connected'] += 1
            for s in range(n):
                for t in sorted(G[s]):
                    prove(G,s,t,stats[n])
    total = sum(stats.values(), Counter())
    for name in sorted(total):
        print(f"{name:<26}", *(f"{stats[n][name]:>7}" for n in range(4,8)),
              f"  total {total[name]:>7}")
    assert total['three_connected']==157 and total['markers']==4404
    assert total['proper_seams']==18 and total['certificates']==29684
    print("All oriented marker and target checks passed. Columns are n=4,5,6,7.")


if __name__ == '__main__':
    main()
