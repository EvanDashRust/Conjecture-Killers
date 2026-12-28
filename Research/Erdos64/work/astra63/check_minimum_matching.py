"""Independent controls for minimum_matching.md. Python 3.10+, no packages."""
from itertools import combinations, product
from math import gcd


def rail_coordinates(w, side, g):
    idx = [i for i, x in enumerate(w) if x == "B" or x == side]

    def rec(A):
        if len(A) == len(idx):
            yield dict(zip(idx, A))
            return
        j = idx[len(A)]
        for b in range(-j-2, j+3):
            for i, a in zip(idx, A):
                x, h = abs(a-b), j-i+2
                if x == 0 or x > h or (h-x) % g or (h+x) in {4, 8}:
                    break
            else:
                yield from rec(A+[b])

    yield from rec([0])


def frames(w, g):
    for P, Q in product(rail_coordinates(w, "P", g), rail_coordinates(w, "Q", g)):
        rungs = [(min(i,j), max(i,j), x, y)
                 for i,x in P.items() for j,y in Q.items()]
        for (l,h,x,y), (a,b,z,t) in combinations(rungs, 2):
            if max(l,a) <= min(h,b):
                continue
            H, D = h-l+b-a+4, abs(x-z)+abs(y-t)
            if H+D in {4, 8} or ((x-z)*(y-t) < 0 and H < D):
                break
            # No condition (H-D) % g on an inverted pair!
        else:
            yield P, Q


def tree_test():
    runs = ["".join(a) for k in range(4) for a in product("PQ",repeat=k)]
    words = (["B"+"".join(a) for a in product("PQ",repeat=4)] +
             ["B"+a+"B" for a in runs] +
             ["B"+a+"X"+b+"B" for a,b in product(runs, repeat=2)])
    assert len(words) == 256 and max(len(w) for w in words) == 9
    # All h<=10 and x>=1. Thus g>=10 is exactly the equality test.
    for g in range(3, 11):
        actual = {w:k for w in words if (k:=sum(1 for _ in frames(w,g)))}
        assert actual == ({"BB":2, "BXB":4} if g==3 else {"BB":2}), actual
        print("fixed-pairing tree test", len(words), "words, g", g, actual)
    # In the gap-3 exchange the two inner images are a,a+3.
    for a in range(-9,10):
        if {a,a+3} & {0,3}:
            continue
        if a<0 and 1-a>3 or a>0 and a+1>3:
            continue
        # A direct Q site strictly between consecutive direct images.
        if any(a<t<a+3 for t in (1,2)):
            continue
        # From a direct edge via both leaves and back on the opposite rail.
        lengths = [1+abs(p-x)+3+abs(q-y)
                   for p,q in ((1,a),(2,a+3)) for x,y in ((0,3),(3,0))]
        assert 8 in lengths


def cycle(n):
    return [{(i+1)%n,(i-1)%n} for i in range(n)]


def join(G,u,v):
    assert u != v and v not in G[u]
    G[u].add(v)
    G[v].add(u)


def graph(n,chords):
    G=cycle(n)
    for u,v in chords:
        join(G,u,v)
    return G


def short_path(G,u,v,steps,used):
    if u == v:
        return steps == 0
    if steps == 0:
        return False
    return any(short_path(G,w,v,steps-1,used|{w}) for w in G[u]-used)


def short_cycle(G):
    for u,adj in enumerate(G):
        for v in adj:
            if v>u and any(short_path(G,u,v,h,{u}) for h in (3,7)):
                return True
    return False


def connectivity(G,omitted):
    allowed=set(range(len(G)))-{omitted}
    todo=[min(allowed)]
    live=set(todo)
    for u in todo:
        for v in G[u]-live-{omitted}:
            todo.append(v)
            live.add(v)
    return allowed==live


def ports(G):
    assert all(len(N) in (2,3) for N in G)
    t=[i for i,N in enumerate(G) if len(N)==2]
    assert len(t)==4
    return t


def port_free_cuts(G):
    # Graphs tested here contain the indicated Hamilton cycle.
    n=len(G)
    assert all((i+1)%n in G[i] for i in range(n))
    t=set(ports(G))
    # A cut of size <=2 must be a single cyclic interval.
    for a in range(n):
        W=set()
        for i in range(n):
            x=(a+i)%n
            if x in t:
                break
            W.add(x)
            if sum(len(G[v]-W) for v in W)<=2:
                return False
    return True


def menus(G,cap=None):
    t=ports(G)
    def allpaths(u,v,used,n):
        if u==v:
            yield used
            return
        if cap is None or n<cap:
            for w in G[u]:
                if not used & (1<<w):
                    yield from allpaths(w,v,used|(1<<w),n+1)
    def paths(u,v,w,x):
        forbidden=(1<<w)|(1<<x)
        return {a^forbidden for a in allpaths(u,v,forbidden|(1<<u),0)}
    def pairs(a,b,c,d):
        U,V=paths(a,b,c,d),paths(c,d,a,b)
        return {(u|v).bit_count()-2 for u in U for v in V if not u&v}
    a,b,c,d=t
    return [pairs(a,b,c,d),pairs(a,c,b,d),pairs(a,d,b,c)]


def check_menus(M):
    good=[bool(V) and gcd(*(x-min(V) for x in V)) in (1,2) for V in M]
    assert sum(good)>=2
    for i,j in combinations(range(3),2):
        minimum=min(M[i]|M[j])
        assert all(good[k] for k in (i,j) if minimum in M[k])


def small_examples():
    # Literal graph with exactly one missing matching.
    G=graph(14,[(3,7),(12,10),(4,2),(8,6),(13,1)])
    assert port_free_cuts(G) and not short_cycle(G)
    M=menus(G)
    assert ports(G)==[0,5,9,11]
    assert M==[set(range(6,13)),set(),set(range(6,13))]
    check_menus(M)
    print("one missing matching",ports(G),[sorted(A) for A in M])
    # A bipartite cyclic cover. Remove two 5-links, leaving a Hamilton cycle.
    p=23
    G=cycle(2*p)
    for i in range(2,p):
        join(G,2*i,(2*i+9)%(2*p))
    assert all((v-x)%2 for x,N in enumerate(G) for v in N)
    assert port_free_cuts(G) and not short_cycle(G)
    M=menus(G,cap=11)
    assert all(all(x%2==0 for x in S) for S in M)
    assert all(any(i+2 in S for i in S) for S in M)
    print("bipartite fixed-pair witnesses",ports(G),
          [min((i,i+2) for i in S if i+2 in S) for S in M])
    # Dropping the port-free cut condition. Each vertical joining subgraph
    # is a two-port behind a two-edge cut. Horizontal rails have fixed total 2.
    F=graph(20,[(1,19),(15,13),(2,6),(11,17),(3,9),(16,0),(7,5),(14,10),(8,12)])
    assert not short_cycle(F) and [i for i,N in enumerate(F) if len(N)==2]==[4,18]
    G=[{1},{0},{3},{2}]
    for a,b in [(0,2),(1,3)]:
        off=len(G)
        G.extend({x+off for x in N} for N in F)
        join(G,a,off+4)
        join(G,b,off+18)
    assert not short_cycle(G) and all(connectivity(G,i) for i in range(len(G)))
    assert sum(len(G[i]-set(range(4,24))) for i in range(4,24))==2
    M=menus(G)
    assert M[0]=={2} and M[2]==set()
    print("port-free cut hypothesis removed",ports(G),[sorted(S) for S in M])


def hamilton_examples():
    # Small structurally diverse checks with a fixed Hamilton cycle.
    # Force 0 to be one port. Every 14-site example of this kind has
    # such a labeling by rotation. No unproved catalogue is used.
    G=cycle(14)
    count=[0,0,0]
    def generate(left,p):
        if len(left)==p:
            count[0]+=1
            if port_free_cuts(G):
                M=menus(G)
                check_menus(M)
                count[1]+=1
                count[2]+=sum(not S for S in M)
            return
        x=min(left)
        rest=left-{x}
        if p:
            generate(rest,p-1)
        for y in sorted(rest-G[x]):
            if any(short_path(G,x,y,h,{x}) for h in (3,7)):
                continue
            join(G,x,y)
            generate(rest-{y},p)
            G[x].remove(y)
            G[y].remove(x)
    generate(set(range(1,14)),3)
    assert count[1]>0 and count[2]>0
    print("14-site Hamilton controls (labeled, eligible, missing pairings)",*count)


if __name__=="__main__":
    assert __debug__
    tree_test()
    small_examples()
    hamilton_examples()
    print("PASS. The tree test uses no congruence on the other pairing.")
