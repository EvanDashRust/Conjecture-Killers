"""A long negative detour and an odd four-port correction in a sparse set of blocks."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
import json


def prefix(values):
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    return sums


def make_matching():
    n = 3375
    order = [(1999*i+1) % n for i in range(n)]
    sizes = [4 if i % 29 == 0 else 1 for i in range(n)]
    bottom_sizes = [0]*n
    for i,y in enumerate(order):
        bottom_sizes[y] = sizes[i]
    starts, other = prefix(sizes), prefix(bottom_sizes)
    p = []
    for i,y in enumerate(order):
        cell = [1,3,0,2] if sizes[i] == 4 else [0]
        p.extend(other[y]+t for t in cell)
    assert sorted(p) == list(range(len(p)))
    return p, sum(s == 4 for s in sizes)


def edge(a,b):
    return min(a,b),max(a,b)


def interval(a,b):
    return {(i,i+1) for i in range(min(a,b),max(a,b))}


def walk(p,edges):
    n = len(p)
    adj = defaultdict(set)
    for a,b in edges:
        assert a < b
        if (a < n) == (b < n):
            assert b == a+1
        else:
            assert b == n+p[a]
        adj[a].add(b)
        adj[b].add(a)
    assert all(len(neighbors) == 2 for neighbors in adj.values())
    start = min(adj)
    seq = [start]
    prev,cur = start,min(adj[start])
    while cur != start:
        seq.append(cur)
        prev,cur = cur,next(iter(adj[cur]-{prev}))
    return seq if len(seq) == len(edges) else None


def certificate():
    p,blocks = make_matching()
    n = len(p)
    rung = lambda x: edge(x,n+p[x])
    l,r = 524,732
    baseline = interval(l,r) | interval(n+p[l],n+p[r]) | {rung(l),rung(r)}
    assert len(walk(p,baseline)) == 2206
    a,b = 31,166
    removed,added = interval(n+p[a],n+p[b]),interval(a,b) | {rung(a),rung(b)}
    assert removed <= baseline and not (baseline & added)
    changed = (baseline-removed) | added
    assert len(walk(p,changed)) == 2049
    for i,j in combinations(range(576,580),2):
        rails = interval(i,j) | interval(n+p[i],n+p[j])
        if len(rails) != 3:
            continue
        assert rails <= changed
        actual = walk(p,(changed-rails) | {rung(i),rung(j)})
        if actual is not None:
            assert len(actual) == 2048 and len(set(actual)) == 2048
            return dict(sites_per_rail=n,marked_blocks=blocks,singleton_blocks=3375-blocks,
                        upper_anchors=[l,r],lower_anchors=[p[l],p[r]],baseline=2206,
                        upper_detour=[a,b],lower_removed=[p[a],p[b]],gain=-157,
                        odd_switch_upper=[i,j],odd_switch_lower=[p[i],p[j]],final=2048,
                        walk_sha256=sha256(",".join(map(str,actual)).encode()).hexdigest())
    raise AssertionError("no connected odd correction")


if __name__ == "__main__":
    print(json.dumps(certificate(),indent=2))
