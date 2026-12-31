"""Finite controls for the strengthened cluster and torso deductions.

No external graph package, order oracle or precomputed witness list is used.
"""
from collections import Counter
from itertools import combinations
from random import Random


def submasks(mask):
    x = mask
    while x:
        yield x
        x = (x-1) & mask
    yield 0


def connected(G, v, allow):
    seen = v & allow
    Q = seen
    while Q:
        b = Q & -Q
        Q ^= b
        nxt = G[b.bit_length()-1] & allow & ~seen
        seen |= nxt
        Q |= nxt
    return seen


def build(n, edges):
    G = [0]*n
    for x, y in edges:
        G[x] |= 1 << y
        G[y] |= 1 << x
    return G


def is_linked(G, L, K):
    # Vertex linkage on a designated even list. K is the allowed vertex mask.
    assert not L & ~K and L.bit_count() % 2 == 0
    for S in submasks(K):
        if S.bit_count() >= L.bit_count()//2:
            continue
        a = L & ~S
        total = a.bit_count()
        need = S.bit_count()+1-(S & L).bit_count()
        options = {0}
        while a:
            f = connected(G, a & -a, K & ~S) & L
            a ^= f
            options |= {w+f.bit_count() for w in tuple(options)}
        if any(need <= x <= total-need for x in options):
            return False
    return True


def pendant_and_projection(C, rng):
    # An original graph on a small cluster. All additional members of the
    # linked list in the enlarged graph are inserted pendant middles.
    for n in range(4, 9):
        for _ in range(250):
            es = [(i,j) for i,j in combinations(range(n), 2) if rng.randrange(5)]
            base = build(n,es)
            tips = [rng.randrange(n) for j in range(4)]
            if rng.randrange(2):
                tips = rng.sample(range(n),4)
            paths = [(x,n+j) for j,x in enumerate(tips)]
            G = build(n+4, es+paths)
            old = (1 << n)-1
            if not is_linked(G, 15 << n, (1 << (n+4))-1):
                C["rejected_pendant_systems"] += 1
                continue
            assert len(set(tips)) == 4
            assert is_linked(base,sum(1 << i for i in tips),old)
            C["preserved_pendant_systems"] += 1


def marker_stripping(C):
    # Exhaust all simple 3-connected graphs through six vertices. For every
    # site subset surviving in a potential torso, two-contact components of
    # the deletion of one marker must contain a marker end.
    for n in range(4,7):
        V = (1 << n)-1
        edges = list(combinations(range(n),2))
        for code in range(1 << len(edges)):
            if 2*code.bit_count() < 3*n:
                continue
            E = [e for j,e in enumerate(edges) if code >> j & 1]
            G = build(n,E)
            if any(g.bit_count() < 3 for g in G):
                continue
            ok = True
            for a,b in edges:
                allow = V ^ (1 << a) ^ (1 << b)
                if connected(G,allow & -allow,allow) != allow:
                    ok = False
                    break
            if not ok:
                continue
            C["three_connected_graphs"] += 1
            for a,b in E:
                H = G.copy()
                H[a] ^= 1 << b
                H[b] ^= 1 << a
                marker = (1 << a) | (1 << b)
                for T in submasks(V):
                    if T.bit_count() < 4:
                        continue
                    rest = V ^ T
                    pairs = set()
                    while rest:
                        U = connected(H,rest & -rest,rest)
                        nbr = 0
                        R = U
                        while R:
                            y = R & -R
                            R ^= y
                            nbr |= H[y.bit_length()-1] & T
                        rest ^= U
                        assert nbr.bit_count() >= 2
                        if nbr.bit_count() == 2:
                            assert U & marker
                            pairs.add(nbr)
                            C["two_touch_components"] += 1
                    assert len(pairs) <= 2
                    C["edge_torso_choices"] += 1


def counts(C, rng):
    for m in range(10, 10000):
        assert 4*(m//2+1-2)/10 >= m/10
        C["cycle_allowances"] += 1
    for _ in range(10000):
        n = rng.randrange(100, 10**8)
        b = rng.randrange(1, n//50+1)
        # At rate 1/2 a first crossing of half from x<=2b costs <=6b.
        assert 8*b < n//2
        C["pruning_thresholds"] += 1
    for _ in range(20000):
        raw = [(rng.randrange(1,100),rng.randrange(0,10)) for j in range(
            rng.randrange(1,22))]
        # Synthetic extrema with p >= 2d+2+p/4, irrespective of actual slots.
        raw = [(d, 3*d+4+a) for d,a in raw]
        w = rng.randrange(0,len(raw)+2)
        cap = rng.randrange(20, 270)
        low = [(d,p) for d,p in raw if p <= cap]
        high = [(d,p) for d,p in raw if p > cap]
        achieved = sum(p-2*d for d,p in low)-sum(d for d,p in high)-w
        charge = sum(p for d,p in low)/4+len(low)-1-len(high)-sum(d for d,p in high)
        assert achieved >= charge
        C["raw_minimum_bills"] += 1


def main():
    C = Counter()
    rng = Random(646462)
    pendant_and_projection(C,rng)
    marker_stripping(C)
    counts(C,rng)
    for key,value in sorted(C.items()):
        print(key,value)


if __name__ == "__main__":
    main()
