"""Construct the partial optimal-cut ring, verify its induced motif and count its completion."""
from collections import Counter
from itertools import combinations


PP = [(i,(i+1)%5) for i in range(5)]
PP += [(5+i,5+(i+1)%5) for i in range(5)]
PP += [(0,5),(2,7)]
PORTS = (1,3,4,6,8,9)


def check_pp():
    color = 858
    for flip in range(1 << 10):
        gain = 0
        for u,v in PP:
            if ((flip>>u) ^ (flip>>v)) & 1:
                gain += 1 - 2*(((color>>u) ^ (color>>v)) & 1)
        changed = sum((flip>>p) & 1 for p in PORTS)
        assert gain <= min(changed, len(PORTS)-changed)


def build(r):
    assert r >= 2
    adj, col = [], []
    def site(bit):
        v = len(col)
        col.append(bit)
        adj.append(set())
        return v
    def edge(u,v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    def path(u,v,length):
        assert (length % 2) == (col[u] ^ col[v])
        seq = [u]
        for step in range(1,length):
            seq.append(site(col[u] ^ (step % 2)))
        seq.append(v)
        for a,b in zip(seq,seq[1:]):
            edge(a,b)
        return seq
    def tree(parent,labels,chain,leaves):
        v = site(1-col[parent])
        edge(parent,v)
        chain = chain + [v]
        if len(labels) == 1:
            leaves[labels[0]] = chain
            return
        mid = len(labels) // 2
        tree(v,labels[:mid],chain,leaves)
        tree(v,labels[mid:],chain,leaves)

    arcs = []
    chords = []
    marked_sites = set()
    for _ in range(r):
        v = [site((858 >> i) & 1) for i in range(10)]
        for a,b in PP:
            edge(v[a],v[b])
        trees = {}
        for i in PORTS:
            leaves = {}
            tree(v[i],[j for j in PORTS if j != i],[],leaves)
            trees[i] = leaves
        for i,j in combinations(PORTS,2):
            a,b = trees[i][j][-1],trees[j][i][-1]
            path(a,b,6+(col[a]^col[b]))
        arcs.append(trees[3][1][::-1] + [v[i] for i in (3,2,1,0,4)] + trees[4][1])
        chords.append(frozenset((v[3],v[4])))
        marked_sites.update(v[i] for i in (3,2,0,4))
    lengths = [6 + (col[arc[-1]] ^ col[arcs[(i+1)%r][0]]) for i,arc in enumerate(arcs)]
    total = sum(len(arc)-1 for arc in arcs) + sum(lengths)
    lengths[-1] += (-total) % 6
    assert lengths[-1] % 2 == (col[arcs[-1][-1]] ^ col[arcs[0][0]])
    ring = []
    for i,arc in enumerate(arcs):
        ring.extend(arc)
        ring.extend(path(arc[-1],arcs[(i+1)%r][0],lengths[i])[1:-1])
    n = len(ring)
    assert n == len(set(ring)) and n % 6 == 0
    perimeter = {frozenset((a,b)) for a,b in zip(ring,ring[1:]+ring[:1])}
    actual = {frozenset((a,b)) for a,b in combinations(ring,2) if b in adj[a]}
    assert len(perimeter) == n and actual == perimeter | set(chords)
    assert all(col[a] != col[b] for a,b in perimeter)
    assert all(col[a] == col[b] for a,b in chords)
    assert {u for u in ring if any(col[u] == col[v] for v in adj[u])} == marked_sites
    assert all(len(nb) in (2,3) for nb in adj)
    h = sum(len(ns)==2 for ns in adj)
    assert all(len(ns)==3 or all(col[v]!=col[w] for w in ns) for v,ns in enumerate(adj))
    # Every triangle has an adjacent pair with a common neighbor; every square
    # gives a pair with two common neighbors. The index completion adds neither.
    common = Counter()
    for ns in adj:
        for a,b in combinations(sorted(ns),2):
            assert b not in adj[a]
            common[a,b] += 1
    assert max(common.values()) == 1
    return n,h,len(adj),2*h*len(adj)


if __name__ == "__main__":
    check_pp()
    for r in (2,3,7):
        n,h,v,host = build(r)
        print(f"pairs={r}, ring={n}, deficits={h}, partial order={v}, cubic completion order={host}")
