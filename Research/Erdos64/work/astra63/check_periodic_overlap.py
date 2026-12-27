"""Arithmetic and local graph checks for periodic_overlap.md. Run with Python 3 and assertions."""
from functools import lru_cache
from itertools import combinations, permutations

P = "01 12 23 34 40"
X = P + " 25 56 60"


def build(units, joins):
    g = {}

    def edge(a,b):
        assert a != b and b not in g.setdefault(a,set())
        g[a].add(b)
        g.setdefault(b,set()).add(a)

    for i,src in enumerate(units):
        for a,b in src.split():
            edge(int(a)+10*i,int(b)+10*i)
    for a,b in joins:
        edge(a,b)
    assert set(map(len,g.values())) <= {2,3}
    return g


def prices(g,x,y):
    # Length of the internal simple path plus one seam.
    def walk(path):
        if path[-1] == y:
            yield len(path)
        else:
            for w in g[path[-1]]:
                if w not in path:
                    yield from walk(path+(w,))
    return tuple(sorted(set(walk((x,)))))


G = {"P":build([P],[]), "X":build([X],[]),
     "Y":build([X,P],[(3,10),(6,11)]),
     "Z":build([X,X],[(3,13),(6,14)]),
     "W":build([X,P,P],[(3,10),(6,11),(1,20),(13,22)])}
sockets = {k:tuple(sorted(v for v in g if len(g[v]) == 2)) for k,g in G.items()}
cost = {k:{uv:prices(g,*uv) for uv in combinations(sockets[k],2)} for k,g in G.items()}
skip = {"X":{(3,5),(4,6),(3,6),(4,5)},
        "Y":{(1,13),(4,13),(5,13)},
        "Z":{(4,16),(5,15)},
        "W":{(21,23),(21,24),(23,24)}}
a,b,c,d = (cost["X"][uv] for uv in [(3,4),(1,3),(3,5),(3,6)])
p,t = cost["P"][(0,1)],cost["P"][(0,2)]
y = cost["Y"][(12,13)]
normal = {v for k,C in cost.items() if k!="P" for uv,v in C.items() if uv not in skip[k]}
anyturn = {v for k,C in cost.items() if k!="P" for v in C.values()}


def plus(mask, costs):
    z = 0
    for r in costs:
        z |= mask << r
    return z


def hit(m):
    return any(m >> (1 << j) & 1 for j in range(2,m.bit_length().bit_length()))


def sumset(words):
    m = 1
    for w in words:
        m = plus(m,w)
    return m


def graph_tests():
    assert (a,b,c,d) == ((2,5,6),(3,4,6,7),(3,5,6),(4,5,7))
    assert (p,t,y) == ((2,5),(3,4),(2,5,9,10,12))
    for k,C in cost.items():
        print(k, "sites",len(G[k]),"sockets",sockets[k])
        for uv,m in C.items():
            if k!="P":
                print(" ",uv,"exception" if uv in skip[k] else "normal",m)
        if k=="P":
            continue
        assert skip[k].issubset(C)
        pairs = set(C)-skip[k]
        # Cover one copy of the sockets by a permutation along legal pairs.
        # For X allow deletion of any one b pair as well.
        # For Y the same check covers the single lost y turn.
        label = {"X":b, "Y":y}.get(k)
        for ban in [None]+[e for e,m in C.items() if m==label]:
            D = pairs - {ban}
            v = sockets[k]
            assert any(all(tuple(sorted(e)) in D for e in zip(v,f)) for f in permutations(v))
            r = 3 if k=="W" else 2
            assert all(D.intersection(combinations(U,2)) for U in combinations(v,r+1))
    assert {e for e,m in cost["X"].items() if m==b} == {(1,i) for i in (3,4,5,6)}
    assert {e for e,m in cost["X"].items() if m==c} == {(3,5),(4,6)}
    assert {e for e,m in cost["Y"].items() if m==y} == {(12,13),(13,14)}
    for i,k in enumerate(G):
        for l in tuple(G)[i:]:
            exceptions = {(m,n) for m in cost[k].values() for n in cost[l].values()
                          if not hit(sumset((m,n)))}
            assert exceptions == {("P","X"):{(p,d)}, ("X","X"):{(a,d),(d,a)},
                                  ("P","Y"):{(t,(6,7,8,9,10,11))}}.get((k,l),set())
    assert {e for e,m in cost["Y"].items() if m==(6,7,8,9,10,11)} == {(1,13)}
    print("Allowed parallel price pairs and normal-pair tests OK")
    for r in range(2,8):
        misses = {(j,i) for j in range(r+1) for i,m in zip("abcd",[a,b,c,d])
                  if not hit(sumset([p]*(r-j)+[t]*j+[m]))}
        print("P count plus one X",r,sorted(misses))


def antichain(ms):
    kept = []
    for x in sorted(set(ms),key=lambda u:(u.bit_count(),u)):
        if not any(y & x == y for y in kept):
            kept.append(x)
    return kept


def margin(mask):
    m = -1000
    i = 1
    while i < mask.bit_length():
        if mask>>i & 1:
            j = i
            while (mask>>j) & 1:
                j += 1
            if j-i >= 6:
                m = max(m,j-1-2*i)
            i = j
        i += 1
    return m


@lru_cache(None)
def turns(r,s):
    """Phase and count at end of r prescribed P and s prescribed non-P turns."""
    if r+s == 0:
        return {(i,0) for i in range(4)}
    w = set()
    if r:
        w.update(((i+1)%4,z+(i==3)) for i,z in turns(r-1,s))
    if s:
        for i,z in turns(r,s-1):
            w.add((i,z))
            if i in (1,2):
                w.add((3-i,z))
    return w


def price_tests():
    assert min(max(m)-2*min(m) for m in normal) >= 1
    assert min(max(m)-2*min(m) for m in anyturn) >= -1
    assert max(v-u for m in anyturn|{p,t} for u,v in zip(m,m[1:])) <= 6
    A = [[1]]
    for j in range(1,11):
        A.append(antichain(plus(x,m) for x in A[-1] for m in normal))
        val = min(map(margin,A[j]))
        print("Normal turns",j,"minimal sumsets",len(A[j]),"guaranteed margin",val if val>-1000 else "none")
    assert all(margin(x) >= 8 for x in A[10])
    # For a non-P pivot keep it separate, even when normal.
    misses = set()
    checks = 0
    for r in range(31):
        for k in range(10):
            for pivot in ("P","other"):
                n = k + (pivot=="other")
                if r+n<3 or (pivot=="P" and not r):
                    continue
                ts = ({j+l for _,j in turns(r-1,k) for l in (0,1)} if pivot=="P"
                      else {j for _,j in turns(r,k)})
                # In the one non-P case retain its exact identity.
                inputs = [sumset([m]) for m in normal] if k==1 else A[k]
                out = [()] if pivot=="P" else [(m,) for m in anyturn]
                for j in sorted(ts):
                    if j>=5:
                        assert r+n>=10 and r-3*j+k-(pivot!="P") >= -2
                        continue
                    for u in inputs:
                        for v in out:
                            w = u
                            for m in [p]*(r-j)+[t]*j+list(v):
                                w = plus(w,m)
                            checks += 1
                            if hit(w):
                                continue
                            assert n <= 1
                            lone = tuple(i for i in range(u.bit_length()) if u>>i & 1)
                            key = v[0] if v else (lone if k else ())
                            misses.add((r,j,key))
    print("Checked prices",checks,"misses",sorted(misses))
    assert misses == {(3,0,()),(5,1,()),(2,2,b),(3,0,c),(4,0,b),(4,1,y)}


if __name__ == "__main__":
    graph_tests()
    price_tests()
