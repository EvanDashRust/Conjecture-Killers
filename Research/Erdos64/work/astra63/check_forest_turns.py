"""Checks for the complementary forest and open-path identities.
All counts with integer inputs, no external packages.
"""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache

assert __debug__
stats = Counter()


def power(a):
    return a > 0 and a & (a-1) == 0


def subsets(S):
    full = S
    while True:
        yield S
        if S == 0:
            return
        S = (S-1) & full


def edges_at(edges, S):
    return [e for i, e in enumerate(edges) if S >> i & 1]


def data(n, edges):
    root = list(range(n))
    deg = [0] * n
    forest = True
    for x, y, _ in edges:
        deg[x] += 1
        deg[y] += 1
        a, b = root[x], root[y]
        if a == b:
            forest = False
        else:
            root = [a if c == b else c for c in root]
    return (sum((d % 2) << i for i, d in enumerate(deg)),
            len({root[i] for i, d in enumerate(deg) if d}),
            max(deg), forest, root)


def compatible(n, roots, X):
    parity = 0
    for v in range(n):
        if X >> v & 1:
            parity ^= 1 << roots[v]
    return parity == 0


@lru_cache(None)
def pairings(items):
    if not items:
        return ((),)
    result = []
    for j in range(1, len(items)):
        for p in pairings(items[1:j]+items[j+1:]):
            result.append(((items[0], items[j]),)+p)
    if len(items) & 1:
        # Choose the loose end first. All remaining lists have even size.
        result = []
        for j in range(len(items)):
            result.extend(pairings(items[:j]+items[j+1:]))
    return tuple(result)


def open_trails(n, edges):
    # Edges of this auxiliary graph are paired half-edge transitions,
    # vertices are the physical links or their compressed chains.
    lists = [[] for _ in range(n)]
    for i, (x,y,w) in enumerate(edges):
        lists[x].append(i)
        lists[y].append(i)
    positions = [pairings(tuple(h)) for h in lists]
    good = 0
    for choices in product(*positions):
        p = list(range(len(edges)))
        closed = False
        for at in choices:
            for x, y in at:
                a, b = p[x], p[y]
                if a == b:
                    closed = True
                p = [a if c == b else c for c in p]
        if closed:
            continue
        totals = Counter()
        for i, (_, _, w) in enumerate(edges):
            totals[p[i]] += w
        if all(power(t+1) for t in totals.values()):
            good += 1
    return good


def tables(n, edges):
    # For each support test all partitions into allowed simple circuits
    # and simple paths with pairwise distinct path endpoints. The total
    # endpoint set is forced by parity of the edge boundary.
    size = 1 << len(edges)
    subs = [edges_at(edges, s) for s in range(size)]
    inf = [data(n, h) for h in subs]
    possible = []
    for s in range(1, size):
        odd, c, md, _, _ = inf[s]
        length = sum(w for _, _, w in subs[s])
        if c == 1 and md == 2 and not odd and power(length):
            possible.append(s)
        if c == 1 and md <= 2 and odd.bit_count() == 2 and power(length+2):
            possible.append(s)
    count = [1]+[0]*(size-1)
    for s in range(1, size):
        for h in possible:
            if h & (s & -s) and (s & h) == h:
                if not (inf[h][0] & inf[s^h][0]):
                    count[s] += count[s^h]
    return subs, inf, count


def exhaustive(n, pairs, all_graphs=True):
    edges = [(a,b,1) for a,b in pairs]
    m = len(edges)
    all_edges = (1<<m)-1
    subs, inf, count = tables(n, edges)
    trail = [open_trails(n,h) for h in subs]
    for graph in (range(1<<m) if all_graphs else [all_edges]):
        left = Counter()
        right = Counter()
        for S in subsets(graph):
            left[inf[S][0]] += count[S]
            _, _, _, isforest, roots = inf[S]
            D = graph ^ S
            if not isforest or not trail[D]:
                continue
            for A in range(1<<n):
                if compatible(n, roots, inf[graph][0]^A):
                    right[A] += trail[D]
        for A in range(1<<n):
            if A.bit_count() % 2 == 0:
                assert (left[A]-right[A]) % 2 == 0
                stats["graph and terminal set"] += 1
                stats["raw left choices"] += left[A]
                stats["raw right choices"] += right[A]
        if all((graph == all_edges, not all_graphs)):
            print("fixture n,m,closed, terminals 0-1", n, m,
                  (left[0], right[0]), (left[3], right[3]))

def compressed(n, edges):
    def options(x,y,w):
        yield "F", []
        yield "D", [(x,y,w)]
        for gap in range(1,w):
            if not power(gap):
                continue
            for i in range(w-gap+1):
                j = w-gap-i
                stubs = []
                if i:
                    stubs.append((x,-1,i))
                if j:
                    stubs.append((y,-1,j))
                yield "split", stubs
        if not power(w):
            yield "gap", []
    _, inf, count = tables(n, edges)
    odd = inf[-1][0]
    left = Counter()
    for S, ways in enumerate(count):
        left[inf[S][0]] += ways
    right = Counter()
    for states in product(*(options(*e) for e in edges)):
        stats["compressed layouts"] += 1
        F = sum(1 << i for i, (tag, _) in enumerate(states) if tag == "F")
        _, _, _, good, roots = inf[F]
        if not good:
            continue
        trails = []
        num = n
        for _, stubs in states:
            for x,y,w in stubs:
                if y < 0:
                    y = num
                    num += 1
                trails.append((x,y,w))
        amount = open_trails(num,trails)
        if not amount:
            continue
        for A in range(1<<n):
            if compatible(n,roots,A^odd):
                right[A] += amount
    for A in range(1<<n):
        assert (left[A]-right[A]) % 2 == 0, (edges,A,left[A],right[A])
        stats["compressed terminal tests"] += 1


def main():
    for n in range(2,6):
        exhaustive(n, list(combinations(range(n),2)))
    # Long path, cubic, single defect, two defective terminals, high hub,
    # and a pair of distinct terminal witnesses at length six.
    exhaustive(7, [(0,2),(2,3),(3,4),(4,5),(5,6),(6,1)], False)
    cube = [(i, i ^ (1<<j)) for i in range(8) for j in range(3)
            if not i>>j&1]
    exhaustive(8, cube, False)
    opened = [e for e in cube if e != (0,1)]
    exhaustive(9, opened+[(0,8),(8,1)], False)
    exhaustive(8, opened, False)
    exhaustive(7, [(0,x) for x in range(1,7)]+[(1,2),(3,4),(5,6)], False)
    exhaustive(12, [(0,2),(2,3),(3,4),(4,5),(5,6),(6,1),
                    (0,7),(7,8),(8,9),(9,10),(10,11),(11,1)], False)
    for a,b,c in product(range(1,6),repeat=3):
        compressed(3, [(0,1,a),(1,2,b),(2,0,c)])
    for n, prices in [(4,(2,2,2,1,1,1)),(4,(1,2,3,4,1,1)),
                      (4,(2,2,2,2,2,2)),(5,(1,1,2,1,1,1,1,1,1,1))]:
        compressed(n, [(*e,w) for e,w in zip(combinations(range(n),2),prices)])
    print("Totals",sorted(stats.items()))
    print("OK")


if __name__ == "__main__":
    main()
