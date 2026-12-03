"""Adversarial small cases for the one-defect cut, including literal physical cycles."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path


def cycles(edges):
    adj = {}
    for a,b in edges:
        adj.setdefault(a,set()).add(b)
        adj.setdefault(b,set()).add(a)
    for start in adj:
        stack = [(start,)]
        while stack:
            path = stack.pop()
            for v in adj[path[-1]]:
                if v == start and len(path) >= 3 and path[1] < path[-1]:
                    yield path
                elif v > start and v not in path:
                    stack.append((*path,v))


def verify_small_rows():
    graphs = roots = assignments = 0
    defects = Counter()
    for n in range(2,5):
        rows = tuple(combinations(range(n),2)) + tuple(combinations(range(n),3))
        for m in range(1,5):
            for Y in combinations_with_replacement(rows,m):
                if sum(len(row)-1 for row in Y) < 2*n-1:
                    continue
                graphs += 1
                counts = [0]*n
                for A in product(*[((),*combinations(y,2)) for y in Y]):
                    deg = Counter(x for p in A for x in p)
                    assignments += 1
                    bad = [x for x in range(n) if deg[x] % 4 in (1,2)]
                    if len(bad) > 1:
                        continue
                    for r in bad or range(n):
                        counts[r] += 1
                        if deg:
                            defects[min(deg[r],3)] += 1
                assert all(c >= 2 and c % 2 == 0 for c in counts)
                assert len(set(p for y in Y for p in combinations(y,2))) < sum(len(tuple(combinations(y,2))) for y in Y)
                roots += n
    return graphs, roots, assignments, dict(sorted(defects.items()))


def verify_leaf():
    # K4 with edge 01 subdivided at 4 and a leaf 5 attached there. The three
    # unused, distinct pair middles make the original threshold 11 exact.
    Q = [(0,2),(0,3),(1,2),(1,3),(2,3),(0,4),(1,4),(4,5)]
    unused = [(0,1),(2,4),(3,4)]
    P = [*Q,*unused]
    assert len(P) == 2*6-1 and len(set(P)) == len(P)
    host = [(x,6+i) for i,row in enumerate(P) for x in row]
    degrees = Counter(x for e in Q for x in e)
    assert degrees[5] == 1 and degrees[4] == 3 and all(degrees[x] >= 3 for x in range(5))
    F = [e for e in Q if 5 not in e]
    assert Counter(x for e in F for x in e)[4] == 2
    double = F + [(a+5,b+5) for a,b in F] + [(4,9)]
    assert min(Counter(x for e in double for x in e).values()) == 3
    host_edges = {frozenset(e) for e in host}
    exact = Counter()
    for c in cycles(double):
        assert all(x < 5 for x in c) or all(x >= 5 for x in c)
        cs = [x%5 for x in c]
        physical = []
        for x,y in zip(cs,cs[1:]+cs[:1]):
            q = tuple(sorted((x,y)))
            physical.extend((x,6+P.index(q)))
        assert len(physical) == len(set(physical)) == 2*len(c)
        assert all(frozenset((x,y)) in host_edges for x,y in zip(physical,physical[1:]+physical[:1]))
        exact[len(c)] += 1
    return dict(sorted(exact.items()))


if __name__ == '__main__':
    assert __debug__
    g,r,a,d = verify_small_rows()
    log = (f"{g} mixed pair/triple row multisets, {r} distinguished-root choices, "
           f"{a} assignments; every zero count even and >=2.\n"
           f"Nonzero feasible assignments by root degree (3 means >=3): {d}.\n"
           "All these qualifying cuts with <=4 branch vertices contain a physical C4.\n"
           f"Square-free exact-threshold example with genuine leaf deletion and bridge: "
           f"all cycles in completed kernel, by length {verify_leaf()}; every literal lift doubled.\n")
    print(log,end='')
    Path(__file__).with_suffix('.log').write_text(log,encoding='utf-8')
