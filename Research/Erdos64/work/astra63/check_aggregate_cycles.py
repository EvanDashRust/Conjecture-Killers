"""Physical controls for AggregateCycles.md. Standard library only."""
from itertools import permutations, combinations, product
from random import Random


def powers():
    tests = 0
    for n in range(4,8):
        positions = range(1,n+1)
        for perm in permutations(positions):
            y = (0,) + perm
            for i,j,k in combinations(positions,3):
                if not y[i] < y[j] < y[k]:
                    continue
                for e in positions:
                    if not (e < i and y[e] > y[k] or e > k and y[e] < y[i]):
                        continue
                    # Trace the two physical caps as site sequences, avoiding
                    # all unnecessary rungs, and check where the unused pivot ends.
                    L = [(0,t) for t in range(i+1)]+[(1,t) for t in range(y[i],-1,-1)]
                    R = [(0,t) for t in range(n+1,k-1,-1)]+[(1,t) for t in range(y[k],n+2)]
                    assert len(set(L+R)) == len(L+R)
                    a,b = (0,e),(1,y[e])
                    if a in R:
                        a,b = b,a
                    assert a in L[1:-1] and b in R[1:-1]
                    tests += 1
    print("explicit power-link cap patterns:",tests)


def closures():
    changes = opposite = 0
    for n in range(4,12):
        for i,j,k,l in combinations(range(n),4):
            for order,zero in product((0,1),repeat=2):
                edge = [(u,(u+1)%n) for u in range(n)]
                pairs = [(i,k),(j,l)] if order == 0 else [(i,l),(j,k)]
                if order == 0:
                    old = [e for u,e in enumerate(edge) if not (i<=u<j or k<=u<l)]
                    changes += 1
                else:
                    old = [e for u,e in enumerate(edge) if i<=u<j or k<=u<l]
                    opposite += 1
                vertex = list(range(n))
                if zero:
                    for a,b in pairs:
                        vertex[b] = a
                    edges = [(vertex[a], vertex[b]) for a,b in old]
                else:
                    edges = old+pairs
                degree = {}
                for a,b in edges:
                    degree[a] = degree.get(a,0)+1
                    degree[b] = degree.get(b,0)+1
                reached = {next(iter(degree))}
                for _ in range(n):
                    for a,b in edges:
                        if a in reached or b in reached:
                            reached.update((a,b))
                assert reached == set(degree)
                assert all(v==2 for v in degree.values())
    print("co-ordered replacements, opposite-ordered closures:", changes, opposite)


def minimal(rng):
    # Enumerate closed trails with actual incidences in a common-end path pair.
    # Test a minimum above a small threshold, conditioned only on the numerical
    # margin present in this example. No dyadic exclusion is assumed.
    cases = tests = 0
    for _ in range(100):
        n = rng.randint(4,8)
        P = list(range(n))
        Q = [0]+rng.sample(P[1:-1],n-2)+[n-1]
        edges = list(zip(P,P[1:]))+list(zip(Q,Q[1:]))
        adj = [[] for _ in P]
        for eid,(a,b) in enumerate(edges):
            adj[a].append((b,eid))
            adj[b].append((a,eid))
        w = [rng.randrange(10,21) for e in edges]
        cycles = {}
        def search(start,v,mask,cost,trace):
            if mask and start==v:
                cycles[mask] = cost,trace
            for u,e in adj[v]:
                if u>=start and not mask>>e&1:
                    search(start,u,mask|(1<<e),cost+w[e],trace+[(u,e)])
        for u in P:
            search(u,u,0,0,[])
        target = 1<<(sum(w).bit_length()-2)
        weight,base = min((c,m) for m,(c,t) in cycles.items() if c>=target)
        trail = cycles[base][1]
        cases += 1
        for start in range(len(trail)):
            x = trail[start][0]
            cost = 0
            for step in range(1,len(trail)):
                v,e = trail[(start+step)%len(trail)]
                cost += w[e]
                if cost > weight-target:
                    break
                assert v != x
                dist = [float("inf")]*n
                dist[x] = 0
                for _ in range(n):
                    for j,(a,b) in enumerate(edges):
                        if not base>>j&1:
                            dist[a] = min(dist[a],dist[b]+w[j])
                            dist[b] = min(dist[b],dist[a]+w[j])
                assert dist[v] >= cost
                tests += 1
    print("minimum trail systems, tested local shortest segments:",cases,tests)


if __name__ == "__main__":
    powers()
    closures()
    minimal(Random(642910))
