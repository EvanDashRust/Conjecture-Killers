"""Finite controls for lifting an off-rim contracted arm bag.

All source and target names are true labels of a simulated small bag.
Disjoint routing in the checks is by explicit adjacency and vertex cuts.
"""
from collections import Counter
from itertools import combinations
from random import Random


def reach(G,starts,ban):
    busy = set(starts) - set(ban)
    Q = list(busy)
    for v in Q:
        for u in G.get(v,()):
            if u not in ban and u not in busy:
                busy.add(u)
                Q.append(u)
    return busy


def partitions(G,allowed,terminals,k):
    for n in range(k+1):
        for d in combinations(sorted(allowed), n):
            ban = set(G)-allowed | set(d)
            pieces = []
            unseen = terminals-set(d)
            while unseen:
                cc = reach(G,{min(unseen)},ban)
                hit = cc & terminals
                pieces.append(len(hit))
                unseen -= hit
            yield n,pieces,len(set(d)&terminals)


def sep_bound(G,allowed,T,c):
    for n,hits,z in partitions(G,allowed,T,(len(T)-1)//c):
        q = {0}
        for h in hits:
            q |= {s+h for s in tuple(q)}
        if any(min(s+z,len(T)-s)>c*n for s in q):
            return False
    return True


def link(G,allowed,pairs):
    n = len(pairs)
    for s in range(n):
        for cut in combinations(sorted(allowed),s):
            source = {x for x,_ in pairs}
            sink = {y for _,y in pairs}
            if not (reach(G,source,(set(G)-allowed)|set(cut)) & sink):
                return False
    return True


def trial(rng,C):
    # Complete graph on contracted names. Actual contacts are independently
    # assigned on their open arms; the heavy orientation can vary per site.
    n = rng.randrange(4,9)
    blob = []
    p = {}
    total = {}
    for i in range(n):
        A = []
        d = 0
        for j in range(rng.randrange(1,5)):
            x = (i,j)
            A.append(x)
            d += rng.randrange(1,100)
            p[x] = d
        total[i] = d+rng.randrange(1,100)
        blob.append(A)
    G = {x:set() for A in blob for x in A}
    def edge(x,y):
        G[x].add(y)
        G[y].add(x)
    for A in blob:
        for x,y in zip(A,A[1:]):
            edge(x,y)
    marks = {}
    for i,j in combinations(range(n),2):
        x,y = rng.choice(blob[i]),rng.choice(blob[j])
        marks[i,j] = (x,y)
        marks[j,i] = (y,x)
        edge(x,y)
    st = {i:rng.choice(blob[i]) for i in range(n)}
    names = list(range(n))
    rng.shuffle(names)
    J = set(names[:n//2])
    K = set(names[n//2:])
    intact = {v for i in K for v in blob[i]}
    targets = {st[i] for i in K}
    # This also tests the case where every other arm was omitted.
    assert sep_bound(G,intact,targets,1)
    C["target_tests"] += 1
    ends = set()
    positions = list(K)
    for i,j in zip(sorted(J),positions):
        x,y = marks[i,j]
        ends.add(y)
        assert x[0]==i and y[0]==j and x in G[y]
        assert p[x]+(total[i]-p[x]) == total[i]
        assert max(p[x],total[i]-p[x])*2 >= total[i]
        C["directed_bills"] += 1
    assert sep_bound(G,intact,ends,3)
    C["head_tests"] += 1
    # A connection through the surviving tails is allowed to change the
    # names it visits arbitrarily, even after both early ends disappear.
    F = {v for A in blob for v in A if v >= st[v[0]]}
    W = F | intact
    seen = set()
    witnessed = []
    for i in sorted(J):
        for j in sorted(K):
            if j in seen:
                continue
            allowed = set(F)
            allowed = {v for v in allowed if v[0] in (i,j)}
            r = reach(G,{st[i]},set(G)-allowed)
            if st[j] in r:
                seen.add(j)
                witnessed.append((st[i],st[j]))
                break
    assert link(G,W,witnessed)
    sources = {u for u,_ in witnessed}
    if sources:
        assert sep_bound(G,W,sources,3)
        C["tail_transfers"] += 1
    C["tail_paths"] += len(witnessed)


def tight_reuse(C):
    # Sample mixed prices and repeated labels on ordered lists.
    # The two opposite-linkage charges may be taken independently.
    rng = Random(640126)
    for n in range(2,120):
        for _ in range(30):
            groups = [rng.randrange(max(1,n//7)) for i in range(n)]
            a = [rng.randrange(1,10000) for i in range(n)]
            b = [rng.randrange(1,10000) for i in range(n)]
            value = sum(max(a[i]+b[i] for i in range(n) if groups[i]==g)
                        for g in set(groups))
            h = n//2
            due = (a[-1]+b[-1] if n%2 else 0)
            for I in (range(h),range(h,2*h)):
                due += sum(a[i] for i in I)
                due += sum(max(b[i] for i in I if groups[i]==g)
                           for g in {groups[i] for i in I})
            assert value<=due
            C["group_budgets"] += 1


if __name__ == "__main__":
    counts = Counter()
    r = Random(641207)
    for _ in range(700):
        trial(r,counts)
    tight_reuse(counts)
    for key,value in sorted(counts.items()):
        print(key,value)
