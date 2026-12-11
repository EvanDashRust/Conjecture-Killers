"""Read the explicit controls as paths and enumerate simple paths/cycles on them."""
from collections import Counter, defaultdict
from itertools import product
if not __debug__:
    raise SystemExit("run with assertions enabled")


class Graph:
    def __init__(self, *paths):
        self.adj = defaultdict(set)
        for p in paths:
            self.add(p)

    def add(self, p):
        for u, v in zip(p, p[1:]):
            assert u != v
            self.adj[u].add(v)
            self.adj[v].add(u)

    def paths(self, start, end, forbidden=()):
        stack = [(start,)]
        while stack:
            path = stack.pop()
            if path[-1] == end:
                yield path
            else:
                stack.extend(path + (v,) for v in self.adj[path[-1]]
                             if v not in path and v not in forbidden)

    def lengths(self, start, end, forbidden=()):
        return {len(p)-1 for p in self.paths(start, end, forbidden)}

    def cycles(self):
        # Start at the smallest vertex, take the smaller of its two cycle neighbors first.
        for start in list(self.adj):
            stack = [(start,)]
            while stack:
                p = stack.pop()
                if len(p) > 2 and start in self.adj[p[-1]] and p[1] < p[-1]:
                    yield p
                stack.extend(p+(v,) for v in self.adj[p[-1]] if v > start and v not in p)

    def low(self):
        assert all(2 <= len(d) <= 3 for d in self.adj.values())
        return {v for v, d in self.adj.items() if len(d)==2}


def dyadic(k):
    return k >= 4 and k & (k-1) == 0


g = Graph([0,1,4,5,2,0], [1,3,4], [6,8,10,11,9,6], [10,7,11], [2,6], [5,7])
assert g.low() == {0,3,8,9}
assert not any(dyadic(len(c)) for c in g.cycles())
for a,b in product([0,3], [8,9]):
    L = g.lengths(a,b)
    assert 6 in L and not any(dyadic(i+4) for i in L)
    for p in g.paths(a,b):
        for q in g.paths(3-a,17-b):
            if set(p).isdisjoint(q):
                assert not dyadic(len(p)+len(q)+2)
                assert min(len(p),len(q)) <= 6
assert 2 in g.lengths(0,3) and 2 in g.lengths(8,9)
g = Graph([1,3,6,7,5,2,4], [3,7], [6,4], [1,0,2])
assert g.low() == {0,1,4,5}
assert sorted(len(p) for p in g.cycles()) == [3,5,6,6,6,7,7]
assert (1,3,7,6,4) in g.paths(1,4)
print("Both four-socket controls passed")

g = Graph([1,3],[2,5],[4,6],[7,8,9],[10,11,12])
for i in range(1,7):
    g.add([0,i,i+6])
assert g.lengths(0,2,{4,5,6,10,11,12}) == {1,4,5}
assert not {4,8} & {len(c) for c in g.cycles()}
for j, v in enumerate((9,10,12,7)):
    x = 13+3*j
    g.add([v,x,x+1])
    g.add([x,x+2])
    if j>=2:
        assert len(g.adj)==(22 if j==2 else 25)
        assert not {4,8} & {len(c) for c in g.cycles()}
print("Sharp local blocks passed")

s, q, t = 0,1,2
g = Graph([s,q,t])
for P,Q,L in [(8,16,{7,16,17}), (32,64,{31,64,65})]:
    a,u,v,b = range(len(g.adj),len(g.adj)+4)
    g.add([s,a,u])
    g.add([v,b,t])
    for x,y,length in [(a,b,P-3), (u,v,Q-4), (u,v,Q-3)]:
        n = len(g.adj)
        g.add([x]+list(range(n,n+length-1))+[y])
    assert {len(p)-1 for p in g.paths(s,t,{q}) if p[1]==a} == L
assert len(g.low()-{q}) == 174
assert g.lengths(s,t,{q}) == {7,16,17,31,64,65}
assert Counter(map(len,g.cycles())) == Counter([19,20,25,91,92,121,38,47,48,71,72,80,81,81,82,9,18,19,33,66,67])
print("All 21 central cycles and both terminal menus passed")

masks = [40,144,240,81,44,14,134,69]
M = [[int(x>>j & 1) for j in range(8)] for x in masks]
for mat in (M,list(zip(*M))):
    rows = [{i for i in range(8) if mat[i][j]} for j in range(8)]
    assert [len(r) for r in rows]==[2,2,4,3,3,3,3,3]
    for omitted in sorted(rows[2]):
        trim = [r-{omitted} if j==2 else r for j,r in enumerate(rows)]
        c = Counter()
        for claim in product(*trim):
            deg = tuple(sum(i in r for r in trim)-claim.count(i) for i in range(8))
            c[deg]+=1
        counts = [c[tuple(2*(i!=v) for i in range(8))] for v in range(8)]
        counts.append(c[(1,1,2,2,2,2,2,2)])
        assert all(x & 1 for x in counts)
        print("parity",omitted,*counts)
