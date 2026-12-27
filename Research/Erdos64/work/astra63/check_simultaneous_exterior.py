"""Small verification of the four-label obstruction, not a search for large graphs.

We leave every very long private path as a single exact integer weight.
A tree is realized explicitly. Quantities that use whole groups of choices
are checked by the separation inequalities in simultaneous_exterior.md.
"""
from collections import Counter
from itertools import combinations

W = 7
labels = list(range(4))
pairs = list(combinations(labels, 2))
distance = {(a,b):(2 if a//2 == b//2 else 4) for a,b in pairs}
desired = {(i,j,w) for i,j in pairs for w in range(-W,W+1)
           if w != distance[i,j]}


def power(x):
    return x >= 4 and x & (x-1) == 0


def check_assignment(mode):
    adj = [set() for _ in range(7)]     # 4=s,5=q,6=t

    def add(x,y):
        assert x != y and x not in adj[y]
        adj[x].add(y)
        adj[y].add(x)

    for x,y in ((0,4),(1,4),(4,5),(5,6),(6,2),(6,3)):
        add(x,y)

    def new_child(x):
        y = len(adj)
        adj.append(set())
        add(x,y)
        return y

    def binary_tree(root, items, prefix=()):
        here = prefix + (root,)
        if len(items)==1:
            return {items[0]:here}
        split = len(items)//2
        return (binary_tree(new_child(root),items[:split],here)
                | binary_tree(new_child(root),items[split:],here))

    groups = {}
    for i,j,w in sorted(desired):
        index = {"separate":w, "paired":0, "mixed":w%3}[mode]
        groups.setdefault((i,j,index),[]).append(w)
    sites = [binary_tree(i,[g for g in groups if i in g[:2]]) for i in labels]

    ends = {}
    for g,shifts in groups.items():
        for i in g[:2]:
            route = list(sites[i][g])
            for _ in range(2*W+2):
                route.append(new_child(route[-1]))
            for w,path in binary_tree(route[-1],shifts,tuple(route[:-1])).items():
                ends[g,w,i] = path
    n = len(adj)
    assert sum(map(len,adj)) == 2*(n-1)
    error = len(desired)*(W+2*n)+n+W
    smallest = 1 << (8 * (error + 10)).bit_length()
    assert 8 * (error + 10) < smallest
    powers = {g:smallest << (3*i) for i,g in enumerate(groups)}
    assert len(powers) == len(set(powers.values()))
    prices = {}
    inner_cycles = 0
    smaller_sum = 0
    for g,shifts in groups.items():
        i,j,_ = g
        D = powers[g]
        assert 7*smaller_sum <= D
        if smaller_sum:
            assert D < D + smallest - error and D + smaller_sum + error < 2*D
        smaller_sum += D
        for w in shifts:
            a,b = ends[g,w,i],ends[g,w,j]
            assert a[0]==i and b[0]==j and set(a).isdisjoint(b)
            length = D - w - (len(a)-1) - (len(b)-1)
            assert length > 2
            # Incidence accounting at the endpoints of a long weighted path.
            add(a[-1],b[-1])
            bare = length + len(a)+len(b)-2
            assert not power(bare + distance[i,j])
            for z in range(-W,W+1):
                assert power(bare+z) == (z==w)
            prices[i,j,w] = bare
        for u,v in combinations(shifts,2):
            removed = sum(len(set(ends[g,u,r]) & set(ends[g,v,r]))-1
                          for r in (i,j))
            C = prices[i,j,u]+prices[i,j,v]-2*removed
            assert D < C < 2*D
            inner_cycles += 1
    assert set(prices) == desired
    assert len(adj[5])==2
    assert all(len(adj[i])==3 for i in [0,1,2,3,4,6])
    assert all(2 <= len(a) <= 3 for a in adj)
    for i,j in pairs:
        if distance[i,j] == 4:
            for offset in range(-W+2,W-1):
                hits = [L for (a,b,_),L in prices.items()
                        if a==i and b==j and power(L+2-offset)]
                assert len(hits) == (offset != -2)
    print(mode, "groups",len(groups),"tree sites",n,
          "internal group cycles",inner_cycles,"shifts",len(prices))
    return prices


def square(g):
    return any(len(g[i]&g[j])>=2 for i,j in combinations(range(len(g)),2))


def short_prices(g):
    records = set()
    for a in labels:
        stack = [(a,)]
        while stack:
            p = stack.pop()
            b = p[-1]
            if b in labels and a < b and len(p)-1 < distance[a,b]:
                records.add((a,b,len(p)-1))
            for y in g[b]:
                if y not in p:
                    stack.append(p+(y,))
    return frozenset(records)


def check_local(prices):
    all_records = {}
    for inside in range(3):
        n = inside + 4
        edges = list(combinations(range(n),2))
        total = 0
        cases = Counter()
        for mask in range(1<<len(edges)):
            g = [set() for _ in range(n)]
            for bit,(x,y) in enumerate(edges):
                if (mask>>bit) & 1:
                    g[x].add(y)
                    g[y].add(x)
            if sum(not g[x] for x in labels)+sum(max(0,3-len(g[i]))
                                                   for i in range(4,n)) > 1:
                continue
            total += 1
            short = short_prices(g)
            assert short and short.issubset(prices)
            if square(g):
                cases["internal square"] += 1
                continue
            all_records.setdefault(short,(inside,mask))
            mismatch = min(short)
            assert mismatch in prices, (inside,mask,g)
            assert power(prices[mismatch]+mismatch[2])
            cases["external witness"] += 1
        print("interior sites",inside,"admissible",total,dict(cases))
    reduced = [q for q in all_records if not any(q>r for r in all_records)]
    print('inclusion-minimal short-price lists',len(reduced))
    universe = sorted(set.union(*(set(q) for q in reduced)))
    for r in range(len(universe)+1):
        hits = [t for t in combinations(universe,r)
                if all(not q.isdisjoint(t) for q in reduced)]
        if hits:
            break
    print('minimum short-price transversal size',r,'count',len(hits))
    print('example',hits[0])
    assert all(all(not q.isdisjoint(t) for q in all_records) for t in hits)
    # Every nontrivial fusion of labels includes at least one of these pairs.
    for i,j in pairs:
        assert power(prices[i,j,0])
    print("all six label fusions passed")


if __name__=="__main__":
    for mode in ("separate","mixed","paired"):
        prices = check_assignment(mode)
    check_local(prices)
