"""Stress the interval tolls and simultaneous receiver thinning."""
from collections import Counter
from itertools import permutations
from random import Random


def check(order, lengths, rng, C):
    n = len(order)//2
    xs = [i for i,x in enumerate(order) if x >= 0]
    ys = [order.index(~order[i]) for i in xs]
    pos = [0]
    for d in lengths:
        pos.append(pos[-1]+d)
    L = pos[-1]
    w = [rng.randint(1,abs(pos[x]-pos[y])) for x,y in zip(xs,ys)]
    def valid(i,j):
        return not (xs[i] < ys[i] < xs[j] or xs[i] < ys[j] < xs[j])
    opt = [(0,[])]
    for j in range(n):
        best = opt[-1]
        for i in range(j):
            if valid(i,j):
                alt = opt[i][0]+w[i]+w[j]
                if alt > best[0]:
                    best = (alt,opt[i][1]+[(i,j)])
        opt.append(best)
    B, pairs = opt[-1]
    t = [2*pos[x]+opt[i][0]+opt[i+1][0] for i,x in enumerate(xs)]
    for i in range(n):
        for j in range(i+1,n):
            if valid(i,j):
                assert t[j]-t[i] >= w[i]+w[j]
        for side in (-1,1):
            near = [j for j in range(n) if 0 < side*(t[j]-t[i]) < w[i]]
            assert sum(w[j] for j in near) <= w[i]
            assert all((ys[j]-xs[j])*side<0 for j in near)
            C["crowded_directions"] += bool(near)
    chosen = []
    for i in sorted(range(n),key=lambda j:-w[j]):
        blocked = next((j for j in chosen if 2*abs(t[i]-t[j]) < w[i]+w[j]),None)
        if blocked is None:
            chosen.append(i)
        else:
            assert abs(t[i]-t[blocked]) < w[blocked]
    assert sum(w) <= 3*sum(w[i] for i in chosen)
    assert sum(w) <= 9*L+6*B
    def hits(p,q):
        a,b=q
        return p!=q and any(xs[a]<ys[j]<xs[b] for j in p)
    graph = {p:set() for p in pairs}
    for p in pairs:
        out = [q for q in pairs if hits(p,q)]
        assert len(out) <= 2
        for q in out:
            graph[p].add(q)
            graph[q].add(p)
            C["conflicts"] += 1
    stack = []
    while graph:
        p = min(graph,key=lambda q:len(graph[q]))
        assert len(graph[p])<=4
        stack.append((p,graph.pop(p)))
        for q in stack[-1][1]:
            graph[q].discard(p)
    colors = {}
    while stack:
        p,nbrs = stack.pop()
        colors[p] = min(set(range(5)) - {colors[q] for q in nbrs})
    assert max(sum(w[i]+w[j] for (i,j),c in colors.items() if c==h)
               for h in range(5))*5 >= B
    assert all(colors[p] != colors[q] or not hits(p,q)
               for p in pairs for q in pairs)
    C["profiles"] += 1


if __name__ == "__main__":
    C = Counter()
    r = Random(641231112)
    # All matched start/recipient orders normalized by first start order.
    from itertools import combinations
    for n in range(1,6):
        for X in combinations(range(2*n),n):
            for perm in permutations(range(n)):
                order = list(range(2*n))
                it = iter(perm)
                for i in range(2*n):
                    order[i]=X.index(i) if i in X else ~next(it)
                check(order,[r.randrange(1,21) for _ in range(2*n-1)],r,C)
                C["exhaustive_orderings"] += 1
    for _ in range(800):
        n=r.randrange(6,60)
        order = list(range(n))+[~i for i in range(n)]
        r.shuffle(order)
        check(order,[r.randrange(1,201) for _ in range(2*n-1)],r,C)
        C["sampled_large"] += 1
    for k,v in sorted(C.items()):
        print(k,v)
