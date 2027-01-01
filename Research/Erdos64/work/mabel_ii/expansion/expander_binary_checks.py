"""Finite controls for the binary signature grouping and odd divisor test.

Run python -B expander_binary_checks.py with NetworkX. No fixture is
assumed to be dyadic-free. The mask representation is over the binary field.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd
from random import Random
import networkx as nx


def echelon(rows):
    p = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in p:
                p[i] = v
                break
            v ^= p[i]
    return list(p.values())


def masks(g, edges):
    rows = []
    for vs in nx.cycle_basis(g):
        rows.append(sum(1 << edges[frozenset(e)]
                        for e in zip(vs, vs[1:]+vs[:1])))
    return rows


def classify(g, edges, basis, out):
    h = g.size()-len(g)+1-len(basis)
    groups = defaultdict(list)
    for edge,j in edges.items():
        groups[sum(1<<i for i,c in enumerate(basis) if c >> j & 1)].append(edge)
    inactive = groups.pop(0, [])
    assert len(inactive) <= 3*h
    costly = [e for row in groups.values() if len(row)>=3 for e in row]
    assert len(costly) <= 24*h
    pairs = [row for row in groups.values() if len(row)==2]
    F = {e for row in pairs for e in row}
    if not h:
        assert not F and not inactive and not costly
    contracted = nx.utils.UnionFind(g)
    for e in edges:
        if e not in F:
            contracted.union(*e)
    vertices = list(contracted.to_sets())
    index = {v:i for i,row in enumerate(vertices) for v in row}
    deg = Counter()
    bmat = []
    for pair in pairs:
        vec = 0
        for edge in pair:
            for v in edge:
                deg[index[v]] += 1
                vec ^= 1 << index[v]
        bmat.append(vec)
    m = len(F)
    n = len(vertices)
    j = len(echelon(bmat))
    assert h >= m-n+1-len(pairs)+j
    if n == 1:
        assert m <= 2*h
        out["one contracted site"] += 1
        return
    assert min(deg.values()) >= 3 and len(deg)==n
    t = sum(d==3 for d in deg.values())
    exc = sum(max(0,d-4) for d in deg.values())
    assert 0 <= 4*j-t <= 4*(h-1)-exc
    if n != 4:
        assert j <= 8*h
    active = set()
    for i in range(n):
        if deg[i] != 4 or any(row >> i & 1 for row in bmat):
            active.add(i)
    rest = nx.MultiGraph()
    for pair in pairs:
        if any(index[v] in active for e in pair for v in e):
            continue
        a,b = (tuple(sorted(index[v] for v in e)) for e in pair)
        assert a == b and a[0] != a[1]
        rest.add_edge(*a)
    assert max(dict(rest.degree).values(),default=0) <= 2
    out["doubled steps"] += rest.size()
    out["nontrivial contractions"] += 1
    out["four-site case"] += n==4


def enumerations():
    rng = Random(717171)
    out = Counter()
    test = [g for g in nx.graph_atlas_g() if 4<=len(g)<=6 and nx.edge_connectivity(g)>=3]
    for g in test:
        edges = {frozenset(e):i for i,e in enumerate(g.edges)}
        b = masks(g,edges)
        subspaces = [[], b]
        for i in range(1,1<<len(b)):
            # All distinct hyperplanes in basis coordinates.
            lead = i.bit_length()-1
            subspaces.append([x ^ (b[lead] if i >> j & 1 else 0)
                              for j,x in enumerate(b) if j!=lead])
        for _ in range(80):
            rows = []
            for _ in range(rng.randrange(len(b)+1)):
                val = 0
                for c in b:
                    if rng.getrandbits(1):
                        val ^= c
                rows.append(val)
            subspaces.append(echelon(rows))
        for s in subspaces:
            classify(g,edges,s,out)
            out["columns"] += len(edges)
            out["subspaces"] += 1
    for k in range(4,100):
        g = nx.circular_ladder_graph(k)
        edges = {frozenset(e):i for i,e in enumerate(g.edges)}
        faces=[]
        for i in range(k):
            j=(i+1)%k
            vs=[i,j,k+j,k+i]
            faces.append(sum(1 << edges[frozenset(e)]
                              for e in zip(vs,vs[1:]+vs[:1])))
        assert len(echelon(faces)) == k
        z=Counter()
        classify(g,edges,faces,z)
        assert z["doubled steps"] == k
        out["prisms"] += 1
    print("Graph columns",dict(out))


def odd_intersection():
    # For distinct nonzero columns, the odd part of the gcd of all
    # weight sums on XORs of the bounded depth divides each column weight.
    rng = Random(72409)
    rows_total = 0
    for dim in range(2,15):
        for _ in range(30):
            m = rng.randrange(1,min(50,1<<dim))
            columns=rng.sample(range(1,1<<dim),m)
            weights=[rng.randrange(1,20)*rng.choice([5,15]) for _ in columns]
            depth=1+(2*m-1).bit_length()
            d=0
            for coeff in range(1,1<<dim):
                if coeff.bit_count() <= depth:
                    x=sum(w for c,w in zip(columns,weights) if (c & coeff).bit_count()%2)
                    d=gcd(d,x)
                    rows_total+=1
            while d%2==0:
                d//=2
            assert d>=5 and all(w%d==0 for w in weights)
    # The parity restriction matters even for a valid binary span.
    # Nonzero length-2 words on the three nonzero columns all have
    # even total unit weight though each individual weight is odd.
    assert [sum((i&c).bit_count()%2 for c in (1,2,3)) for i in (1,2,3)] == [2]*3
    print("Bounded-depth XOR rows",rows_total)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    enumerations()
    odd_intersection()
