"""Finite arithmetic and physical access tests for the recursive crossing notes."""
from itertools import combinations, product


def adjacency(n, edges):
    g = [set() for _ in range(n)]
    for a, b in edges:
        g[a].add(b)
        g[b].add(a)
    return g


def connected(g, omitted):
    kept = set(range(len(g))) - omitted
    queue = [next(iter(kept))]
    visited = set(queue)
    for a in queue:
        for b in g[a] & kept - visited:
            visited.add(b)
            queue.append(b)
    return visited == kept


def paths(g, s, t, forbid=()):
    def walk(path):
        x = path[-1]
        if x == t:
            yield path
            return
        for y in g[x] - set(path) - set(forbid):
            yield from walk(path + [y])
    yield from walk([s])


def torsos():
    # C3, C4, diamond, K4 underneath the extra apex.
    n3 = [(0,1),(1,2),(0,2)]
    c4 = [(0,1),(1,2),(2,3),(0,3)]
    d4 = c4 + [(0,2)]
    k4 = d4 + [(1,3)]
    for n, edges in [(3,n3), (4,c4), (4,d4), (4,k4)]:
        for k in range(3,n+1):
            for R in combinations(range(n), k):
                graph = adjacency(n+1, edges+[(x,n) for x in R])
                if all(connected(graph,set(c)) for c in combinations(range(n+1),2)):
                    yield n, edges, R


def checks(n, edges, R):
    g = adjacency(n, edges)
    idx = {tuple(sorted(e)):i for i,e in enumerate(edges)}
    tests = []
    for r,t in combinations(R, 2):
        plist = []
        for path in paths(g,r,t):
            mask = sum(1 << idx[tuple(sorted((u,v)))] for u,v in zip(path,path[1:]))
            plist.append(mask)
        first = plist[0]
        for other in plist[1:]:
            def ix(k):
                return [j for j in range(len(edges)) if (k>>j)&1]
            tests.append((r,t,ix(first & ~other),ix(other & ~first)))
    return tests


def weight_control():
    count = successes = small = groups = 0
    for n, edges, R in torsos():
        groups += 1
        eqs = checks(n,edges,R)
        for w in product(range(8),repeat=len(edges)):
            count += 1
            for _,_,pos,neg in eqs:
                if (sum(w[i] for i in pos)-sum(w[i] for i in neg))%8:
                    break
            else:
                assert all((2*x)%8==0 for x in w), (n,edges,R,w)
                successes += 1
        for w in product((1,2,3),repeat=len(edges)):
            for r in R:
                small += 1
                assert any((sum(w[i] for i in pos)-sum(w[i] for i in neg))%8
                           for a,b,pos,neg in eqs if r in (a,b)), (n,edges,R,r,w)
    print("rooted torsos, mod-8 assignments, all-pairs congruent, short rooted tests",
          groups,count,successes,small)

def nested(depth, left=1, right=1):
    # Exact parallel child, extra surrounding series links, then a sibling bypass.
    edges = [(0,1),(1,2),(2,3),(0,4),(4,5),(5,3)]
    lo,hi,n,price = 0,3,6,3
    for level in range(depth):
        interior = set(range(n)) - {lo,hi}
        l,r = (left,right) if level+1==depth else (1,1)
        left_sites = list(range(n,n+l))
        right_sites = list(range(n+l,n+l+r))
        main = left_sites+[lo]
        back = [hi]+right_sites
        n += l+r
        x,y = main[0],back[-1]
        price += l+r
        opposite = [x]+list(range(n,n+price-1))+[y]
        n += price-1
        for seq in [main,back,opposite]:
            edges.extend(zip(seq,seq[1:]))
        old_lo,old_hi = lo,hi
        lo,hi = x,y
    return adjacency(n,edges),price,x,y,main,back,opposite,interior,old_lo,old_hi


def detour_control():
    cases = prefixes = high = outside = access = 0
    for depth in range(1,6):
        for l,r in product(range(1,4), repeat=2):
            g,n,x,y,left,right,other,C,a,b = nested(depth,l,r)
            cases += 1
            assert {len(p)-1 for p in paths(g,x,y)}=={n}
            for e in (a,b):
                for tip in (x,y):
                    assert next(paths(g,tip,e,(C|{a,b})-{e}),None)
                    access += 1
            bare = set(range(len(g))) - set(other)
            for d in bare:
                if len(g[d])!=2:
                    continue
                for path in paths(g,x,d,set(other[1:])):
                    prefixes += 1
                    if len(path)-1>n-1:
                        high += 1
                    if d not in C:
                        outside += 1
                        assert len(path)-1<=n-1
                        if len(path)-1==n-1:
                            assert d==right[-2]
                    if d in C:
                        assert any(len(p)-1!=n-l-r for e in (a,b)
                                   for p in paths(g,e,d,set(range(len(g)))-(C|{a,b})))
    print("nested graphs, prefixes, overshoots, outer joints, two-sided accesses",
          cases,prefixes,high,outside,access)
    assert high
    g,n,x,y,_,_,other,C,a,b = nested(1)
    lengths = sorted({len(p)-1 for p in paths(g,x,1,set(other[1:]))})
    assert lengths==[2,6] and n==5
    print("small obstruction to unrestricted prefix bound", n, lengths)


def color_control():
    # Equalities involving the omitted side and the prospective label matter.
    trials = 0
    for a,b,c in product(range(5),repeat=3):
        if a==b or a==c:
            continue
        trials += 1
        kept = sum(bits[a]==1 and bits[b]==0 and bits[c]==0
                   for bits in product((0,1), repeat=5))
        assert kept == (8 if b==c else 4)
    print("ordered color triples", trials)


if __name__ == "__main__":
    detour_control()
    color_control()
    weight_control()
