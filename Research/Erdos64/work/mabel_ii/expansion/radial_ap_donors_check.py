"""Finite controls for the signed donor and overlap lemmas."""
from fractions import Fraction
from itertools import combinations, permutations
from random import Random

rng = Random(20370)


def centers():
    total = 0
    for n in range(5,9):
        for order in permutations(range(n)):
            triple = next(((a,b,c) for a,b,c in combinations(order,3)
                           if a < b < c or a > b > c), None)
            assert triple
            a,b,c = triple
            p = list(range(n))
            def sub(ar,x,y):
                i, j = ar.index(x), ar.index(y)
                return list(ar[i:j+1]) if i < j else list(ar[j:i+1][::-1])
            paths = []
            for v in (a,c):
                paths.append(sub(p,b,v)+[n+x for x in sub(order,v,b)])
            U,V = paths
            assert U[0]==V[0]==b and U[-1]==V[-1]==n+b
            assert set(U) & set(V) == {b,n+b}
            assert all(len(z)==len(set(z)) for z in paths)
            total += 1
    print("two spoke bypasses in arbitrary backbone orders", total)


def dual_landings():
    count = 0
    for _ in range(2000):
        k = rng.randint(11,100)
        pairs = [tuple(sorted(rng.sample(range(k),2))) for _ in range(k)]
        sites = set(range(k))
        for j in (0,1):
            sites -= set(sorted(range(k),key=lambda i:pairs[i][j],
                                reverse=bool(j))[:2])
        assert len(sites) >= k-4
        i = min(sites)
        low,high = pairs[i]
        A = {m for m,(p,q) in enumerate(pairs) if m!=i and p<=low}
        B = {m for m,(p,q) in enumerate(pairs) if m!=i and q>=high}
        assert len(A)>=2 and len(B)>=2
        first = min(A)
        last = min(B-{first})
        assert pairs[first][0]<=low<high<=pairs[last][1]
        count += 1
    print("one special tripod, two bracketing records", count)


def slabs():
    count = 0
    for c in range(1,1000):
        s = c+2
        for L in (1000,2000,8192):
            assert (c+1)*L/28-s >= s*L/50
            count += 1
    print("both paid slab sides after restoring cut", count)


def margins():
    tests = 0
    for s in range(1,251):
        sigma = Fraction(s, 500)
        eps = sigma/10000
        tau = sigma/10**9
        assert 5*eps < sigma/2-20*eps
        assert 1-eps/3 < 1-eps/4
        assert 1-eps/2+eps/8 < 1-eps/5
        assert (1-sigma/400000)+40*tau < 1-2000*tau
        assert 40*tau+1-100*tau < 1-20*tau
        assert 5*tau+1-20*tau < 1-tau
        tests += 1
    print("fixed exponent margins", tests)


def multi_rail():
    count = 0
    for rows in range(1, 8):
        for _ in range(100):
            rails = [[(i,j) for j in range(200)] for i in range(rows)]
            bins = [Q[l:l+12] for Q in rails for l in range(7,180,20)]
            picked = rng.sample(bins,rng.randint(1,len(bins)))
            points = {x for part in picked for x in part}
            for Q in rails:
                hits = sorted(set(Q)&points)
                if not hits:
                    continue
                a,b=hits[0],hits[-1]
                assert a!=b
                assert not set(Q[:Q.index(a)]+Q[Q.index(b)+1:])&points
                assert not any(a in part[1:-1] or b in part[1:-1] for part in picked)
                count += 1
    print("first and last contacts on separated active bins", count)


def near():
    """Common target of two unaligned stars, permitting path overlap."""
    from itertools import product
    import networkx as nx
    count = 0
    exceptions = 0
    for k in range(0,5):
        shared = tuple(range(k))
        for perm in permutations(shared):
            for j,l in product(range(k+1), repeat=2):
                G = nx.Graph()
                a = ("p",)+shared[:j]+("i",)+shared[j:]+("z",)
                b = ("q",)+perm[:l]+("j",)+perm[l:]+("z",)
                nx.add_path(G,a)
                nx.add_path(G,b)
                assert (any("i" in P for P in nx.all_simple_paths(G,"p","j"))
                        or any("j" in P for P in nx.all_simple_paths(G,"q","i")))
                count += 1
            x = shared
            if k:
                for q in range(k+1):
                    a = ("p", "j")+x[:q]+("i",)+x[q:]+("z",)
                    assert a.index("j") < a.index("i")
                    exceptions += 1
    print("common-target path order / earlier centers", count, exceptions)


def pairs():
    count = 0
    for start in range(0,25):
        for partner in range(0,25):
            if start == partner or (start-partner)%5:
                continue
            for d in (1,2):
                for p in range(25):
                    if p in (start,partner) or abs(start-p)==d:
                        continue
                    middle = sorted((start,p,partner))[1]
                    charge = 2*d if middle==start else 2*(abs(start-middle)-d)
                    assert 0<abs(charge)<=50
                    count += 1
    print("paired displaced contacts",count)


if __name__ == "__main__":
    centers()
    dual_landings()
    slabs()
    margins()
    multi_rail()
    near()
    pairs()
