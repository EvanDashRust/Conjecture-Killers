"""Global two-difference witnesses for fixed seam and marker-star swaps."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from check_two_differences import atlas, three, marker_data


def verify(G, s, t, stats):
    edges, _, arr, seams = marker_data(G,s,t)
    stats['markers'] += 1
    stats['proper_seams'] += len(seams)
    checks = [tuple(sorted(cut)) for cut in seams]
    for root in (s,t):
        star = [i for i,e in enumerate(edges) if root in e]
        checks.extend(combinations(star,2))
    stats['star_pairs'] += len(checks) - len(seams)
    pairs = {p+q:(p,q) for p,q in combinations_with_replacement(arr,2)}
    for i,j in checks:
        delta = (2 << (4*i)) - (2 << (4*j))
        z = next((z for z in pairs if z+delta in pairs), None)
        assert z is not None, (s,t,edges,i,j)
        # Audit the selected witness directly as a list of true edges.
        dif = Counter()
        for sign,row in ((1,pairs[z+delta]),(-1,pairs[z])):
            for w in row:
                route = arr[w]
                assert route[0]==s and route[-1]==t and len(route)==len(set(route))
                for x,y in zip(route,route[1:]):
                    assert y in G[x] and {x,y}!={s,t}
                    dif[tuple(sorted((x,y)))] += sign
        assert {e:q for e,q in dif.items() if q} == {edges[i]:2, edges[j]:-2}
        stats['verified'] += 1


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    stats = {n:Counter() for n in range(4,8)}
    for G in atlas():
        if three(G):
            for s in range(len(G)):
                for t in sorted(G[s]):
                    verify(G,s,t,stats[len(G)])
    total = sum(stats.values(), Counter())
    for name in sorted(total):
        print(f"{name:<18}", *(f"{stats[n][name]:>7}" for n in range(4,8)),
              f"  total {total[name]:>7}")
    assert total['markers']==4404 and total['proper_seams']==18
    assert total['verified']==total['star_pairs']+total['proper_seams']
    print("Every seam and terminal-star swap passed. Columns are n=4,5,6,7.")


if __name__ == "__main__":
    main()
