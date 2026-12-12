"""Direct edge subsets through seven vertices. No ear generation."""
from itertools import combinations
from small_matching import run


def qualifies(g):
    n = len(g)
    assert n < 8
    if any(len(g[x]) < 3-(x<4) for x in g):
        return False
    for x,y in combinations(g,2):
        if len(g[x] & g[y]) >= 2:
            return False
    adj = {x:set(g[x]) for x in g}
    for x in range(4):
        adj[x].add(x^1)
    for u,v in combinations(g,2):
        pool = set(g)-{u,v}
        reached = {min(pool)}
        while True:
            more = pool & set.union(*(adj[x] for x in reached)) - reached
            if not more:
                break
            reached |= more
        if pool != reached:
            return False

    def paths(p):
        if p[-1] in (2,3):
            yield p
        for v in g[p[-1]]:
            if v not in p:
                yield from paths(p+(v,))

    proper = {(x,y):[] for x in (0,1) for y in (2,3)}
    allp = {xy:[] for xy in proper}
    for x in (0,1):
        for p in paths((x,)):
            xy = x,p[-1]
            allp[xy].append(len(p)-1)
            if all(v>=4 for v in p[1:-1]):
                proper[xy].append(len(p)-1)
    A = min(min(proper[0,y])+min(proper[1,y^1]) for y in (2,3))
    G = max(max(allp[0,y])+max(allp[1,y^1]) for y in (2,3))
    return G-2*A<=4


def direct(n):
    es = sorted(set(combinations(range(n),2))-{(0,1),(2,3)})
    count = 0
    for size in range(len(es)+1):
        for choice in combinations(es,size):
            g = {x:set() for x in range(n)}
            count += 1
            for x,y in choice:
                g[x].add(y)
                g[y].add(x)
            if qualifies(g):
                yield tuple(tuple(sorted(g[x])) for x in range(n))
    print(n,"vertices",count,"edge sets")


if __name__ == "__main__":
    generated = run(True)
    found = {g for n in range(4,8) for g in direct(n)}
    assert generated == found, generated ^ found
    print("agree on all",len(found),"labelled solutions")
