"""Independent local calculations for two_flexible_pairings and its applications.
Pure Python 3. No files, graph census, or external libraries are required.
"""
from itertools import product, combinations


def edge(x, y):
    assert x != y
    return min(x, y), max(x, y)


links = tuple(product(range(3), range(3, 6)))


def smooth(G, R):
    """Trim the named edges, suppress bivalents, recognize a simple K3,3."""
    E = G - set(R)
    V = {x for uv in G for x in uv}
    while True:
        d2 = next((v for v in V if sum(v in t for t in E) == 2), None)
        if d2 is None:
            break
        near = [sum(t) - d2 for t in E if d2 in t]
        E -= {t for t in E if d2 in t}
        V.remove(d2)
        if near[0] == near[1] or edge(*near) in E:
            return []
        E.add(edge(*near))
    if len(V) != 6 or len(E) != 9:
        return []
    nbrs = set(frozenset(sum(t)-v for t in E if v in t) for v in V)
    if len(nbrs) != 2 or any(len(r) != 3 for r in nbrs):
        return []
    return set(nbrs)


def subdivide(hits):
    return (set(links) - set(hits)) | {
        edge(q, i) for i, pair in enumerate(hits, 6) for q in pair}


# Fan lemma and the explicit four-row table.
n = 0
for hits in combinations(links, 3):
    F = subdivide(hits) | {(6, 9), (7, 9), (8, 9)}
    assert any(smooth(F, R) for R in combinations([e for e in F if 9 not in e], 2))
    n += 1
print("All three-segment fans:", n)
for T, R, classes in [
    ("030405", "1324", "678059"),
    ("030414", "0613", "278459"),
    ("030415", "0613", "278459"),
    ("031425", "0413", "678259"),
]:
    pairs = lambda x: list(zip(map(int, x[::2]), map(int, x[1::2])))
    F = subdivide(pairs(T)) | {(6, 9), (7, 9), (8, 9)}
    assert smooth(F, pairs(R)) == {frozenset(map(int, classes[:3])),
                                   frozenset(map(int, classes[3:]))}
print("Table of rooted fans: 4 checked")

# An extra ear at two different segments. Order the two hits, requiring the
# first to become a branch. At independent edges test either cross removal.
n = 0
for A, B in product(links, repeat=2):
    if A == B:
        continue
    F = subdivide((A, B)) | {(6, 7)}
    both = set(A) & set(B)
    drop = ([(next(iter(both)), 7)] if both else
            [(A[0], B[1]), (B[0], A[1])])
    for gone in drop:
        C = smooth(F, {gone})
        assert C and 6 in set.union(*map(set, C))
        n += 1
print("Rerouted segment choices:", n)

# K3,3 with X=0, Y=3, a=4, b=5, c=1, d=2. Test the parity calculation
# on every assignment of signs to the eight physical segments.
n = 0
X, Y, a, b, c, d = 0, 3, 4, 5, 1, 2
phys = links[1:]
for valuation in product((0, 1), repeat=8):
    val = dict(zip(phys, valuation))
    cost = lambda cyc: sum(val.get(edge(i,j), 0) for i,j in zip(cyc,cyc[1:])) % 2
    triangles = [
        cost((a,X,b,c,a)), cost((a,X,b,d,a)),
        cost((c,Y,d,a,c)), cost((c,Y,d,b,c))]
    assert sum(triangles) % 2 == 0
    if triangles == [1, 0, 1, 0]:
        assert cost((X,Y,c,a,X)) == cost((X,Y,d,a,c,b,X))
    if triangles == [1, 1, 0, 0]:
        assert len({cost((c,t,d)) for t in (a,b,Y)}) == 1
    n += 1
print("All signed K3,3 remainders:", n)


def paths(edges, source, dest, path=()):
    if source == dest:
        yield path + (source,)
        return
    for pair in edges:
        if source not in pair:
            continue
        nxt = sum(pair)-source
        if nxt not in path:
            yield from paths(edges, nxt, dest, path+(source,))


def two_routes(E, a,b,c,d):
    return {len(P)+len(Q)-2 for P in paths(E,a,b) for Q in paths(E,c,d)
            if set(P).isdisjoint(Q)}


n = 0
for i,j,k in product(range(1, 4), repeat=3):
    # Base theta tracks 0-a-b-1, 0-c-1, 0-d-1. Subdivide terminal ends
    # consistently so all three tracks have one parity.
    G = {(0,2),(2,3),(3,1),(0,4),(4,1),(0,5),(5,1)}
    marker = 6
    for v, l in ((2, 2*i-2),(4,2*j-1),(5,2*k-1)):
        if l:
            G.remove((0, v))
            trace = [0] + list(range(marker, marker+l)) + [v]
            G.update(edge(x,y) for x,y in zip(trace, trace[1:]))
            marker += l
    T = [two_routes(G,2,u,*sorted({3,4,5}-{u})) for u in (3,4,5)]
    assert all(T) and len({w%2 for A in T for w in A}) == 1
    n += 1
print("Three-track 2,1,1 controls:", n)

# Interlacement and adaptive simultaneous changes. Represent the original
# circuit by successive occurrences; each occurrence has an in and out stub.
def words(X):
    if not X:
        yield []
        return
    p = X[0]
    for q in X[1:]:
        for rest in words([z for z in X if z not in (p,q)]):
            yield [(p,q)] + rest


def circuit(matching, choice):
    n = 2*len(matching)
    outside = {}
    for i in range(n):
        a,b = 2*i+1, 2*((i+1)%n)
        outside[a] = b
        outside[b] = a
    inside = {}
    for i,(u,v) in enumerate(matching):
        a,b,c,d = 2*u,2*u+1,2*v,2*v+1
        for j,k in [((a,b),(c,d)), ((a,c),(b,d)), ((a,d),(b,c))][choice[i]]:
            inside[j] = k
            inside[k] = j
    x = 0
    for t in range(1,n+1):
        x = outside[inside[x]]
        if x == 0:
            return t == n
    raise AssertionError


def interlace(a,b):
    x,y = a
    return (x < b[0] < y) != (x < b[1] < y)


n = clean = 0
for m in range(1, 6):
    for M in words(list(range(2*m))):
        n += 1
        for i,j in combinations(range(m), 2):
            ch = [2 if k in (i,j) else 0 for k in range(m)]
            assert circuit(M,ch) == interlace(M[i],M[j])
        for mask in range(1 << m):
            bad = [i for i in range(m) if mask >> i & 1]
            if any(interlace(M[i],M[j]) for i,j in combinations(bad,2)):
                continue
            ch = [int(i in bad) for i in range(m)]
            assert circuit(M,ch)
            clean += 1
            for i in range(m):
                if i not in bad:
                    ch[i] = 1
                    if not circuit(M,ch):
                        ch[i] = 2
                        assert circuit(M,ch)
print("Cyclic double-occurrence words:", n)
print("Noninterlacing selections and subsequent adaptive switches:", clean)
