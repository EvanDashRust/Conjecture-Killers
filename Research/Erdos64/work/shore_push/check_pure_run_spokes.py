"""Independent vertex-level verification of the pure-run perimeter tests."""

from collections import Counter
from itertools import combinations, permutations
import json
from pure_run_four_spokes import four_lengths


def physical(perm, budget):
    n = len(perm)
    adj = [set() for _ in range(2*n)]
    def add(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for i,y in enumerate(perm):
        if i < n-1:
            add(i,i+1)
        add(n+i,n+(i+1)%n)
        add(i,n+y)
    counts, witnesses = Counter(), {}
    for root in range(2*n):
        def dfs(path, used, spokes):
            here = path[-1]
            for nxt in adj[here]:
                count = spokes + ((here<n)!=(nxt<n))
                if count > budget:
                    continue
                if nxt == root and len(path)>=3 and path[1]<here:
                    key = (len(path), count)
                    counts[key] += 1
                    witnesses.setdefault(key, path)
                if nxt > root and nxt not in used:
                    dfs(path+[nxt], used|{nxt}, count)
        dfs([root], {root}, 0)
    return counts,witnesses


def combinatorial(perm):
    n = len(perm)
    counts = Counter({(n,0):1})
    for i,j in combinations(range(n),2):
        d = (perm[j]-perm[i])%n
        for gap in (d,n-d):
            counts[(2+j-i+gap,2)] += 1
    for sites in combinations(range(n),4):
        for length in four_lengths(n,sites,tuple(perm[i] for i in sites)):
            counts[(length,4)] += 1
    return counts


if __name__ == "__main__":
    checks = 0
    for n in range(3,8):
        for tail in permutations(range(1,n)):
            p = (0,)+tail
            assert physical(p,4)[0] == combinatorial(p)
            checks += 1
    p = (0,2,8,4,6,3,5,1,7,9)
    counts,witnesses = physical(p,len(p))
    dyadics = {(k,r):c for (k,r),c in counts.items() if not k&(k-1)}
    assert dyadics and all(r>=4 for _,r in dyadics)
    print(json.dumps(dict(small_permutations=checks, order=2*len(p),
        permutation=p, dyadic_counts=[[k,r,c] for (k,r),c in sorted(dyadics.items())],
        first_dyadic=witnesses[min(dyadics)]), indent=2))
