"""Check movable targets and the physical extension across a leaf block."""
from itertools import combinations
from math import gcd


def graph(n,edges):
    g = [set() for _ in range(n)]
    for a,b in edges:
        assert a!=b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    return g


def two_connected(g):
    for deleted in range(len(g)):
        found = [int(not deleted)]
        for a in found:
            found.extend(g[a]-{deleted}-set(found))
        if len(found)!=len(g)-1:
            return False
    return True


def lengths(g,s,t):
    def extend(path):
        if path[-1]==t:
            yield len(path)-1
        else:
            for v in g[path[-1]]-set(path):
                yield from extend(path+[v])
    return set(extend([s]))


def difference_gcd(S):
    return gcd(*(a-min(S) for a in S))


def check(g):
    P = {i for i,N in enumerate(g) if len(N)==2}
    if len(P)<2:
        return 0
    n = 0
    for u in P:
        works = {v for v in P-{u} if difference_gcd(lengths(g,u,v)) in (1,2,4)}
        assert works
        for banned in P-{u}:
            if len(P)>2:
                assert works-{banned}
                n += 1
    return n


def small(n):
    edges = list(combinations(range(n),2))
    count = tested = 0
    for m in range(1<<len(edges)):
        if m.bit_count()<n:
            continue
        g = graph(n,(e for i,e in enumerate(edges) if m>>i&1))
        if min(map(len,g))<2 or any(len(x&y)>1 for x,y in combinations(g,2)):
            continue
        if two_connected(g):
            count += 1
            tested += check(g)
    print(n,"square-free 2-connected fixtures",count,"forbidden-target tests",tested)


def joint_control():
    # Two copies of the theta with arm lengths 2,3,3, with a bridge between their joints.
    base = [(0,1),(1,2),(2,3),(3,4),(4,0),(2,5),(5,6),(6,0)]
    G = graph(7,base)
    assert two_connected(G)
    for q in range(3,18):
        P = graph(q,[(i,(i+1)%q) for i in range(q)])
        if q!=4:
            assert check(P)==q*(q-1)
    assert check(G)==20
    H = graph(14,base+[(i+7,j+7) for i,j in base]+[(1,8)])
    assert not two_connected(H)
    assert len(H[1])==len(H[8])==3
    fixed = min(lengths(H,1,10))
    L = lengths(G,3,1)
    combined = lengths(H,3,10)
    assert {v+fixed for v in L} <= combined and difference_gcd(L)==1
    print("Lift through the joint",sorted(L),"outside",fixed,"whole",sorted(combined))


if __name__=="__main__":
    for n in range(3,7):
        small(n)
    joint_control()
