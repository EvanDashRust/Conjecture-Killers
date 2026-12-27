"""Finite controls only for the fixed true-slot partner and gate."""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter


def connected(adj, mask):
    if not mask:
        return True
    reached = new = mask & -mask
    while new:
        i = (new & -new).bit_length() - 1
        new ^= 1 << i
        nxt = adj[i] & mask & ~reached
        reached |= nxt
        new |= nxt
    return reached == mask


def check_open_sides(n):
    # Open vertices 0..n-1, entry x=n and labels y=n+1, z=n+2.
    # This tests the logical shape after the physical incidence test,
    # not whether a gate can actually succeed in the comparison class.
    bare = (1 << n) - 1
    sides = list(combinations(range(n), 2))
    stats = Counter()
    for code in range(1 << len(sides)):
        graph = [0] * (n + 3)
        for k, (i, j) in enumerate(sides):
            if (code >> k) & 1:
                graph[i] |= 1 << j
                graph[j] |= 1 << i
        if not connected(graph, bare):
            continue
        for count in (1,2):
            for contacts in combinations(range(n),count):
                adj = graph[:]
                for i in contacts:
                    adj[i] |= 1 << n
                    adj[n] |= 1 << i
                for p,r in product(range(n), repeat=2):
                    g = adj[:]
                    g[p] |= 1 << (n+1)
                    g[r] |= 1 << (n+2)
                    if any(g[v].bit_count() < 3 for v in range(n)):
                        continue
                    good = True
                    for S in range(1,bare+1):
                        neighbors = 0
                        for v in range(n):
                            if (S >> v) & 1:
                                neighbors |= g[v]
                        if (neighbors & ~S).bit_count() < 3:
                            good = False
                            break
                    if not good:
                        continue
                    if n==1:
                        assert count==1 and p==r
                        stats["single site"] += 1
                        continue
                    u = n if count==2 else contacts[0]
                    mask = bare | (1 << u)
                    assert len({p,r,u}) == 3 and mask.bit_count() >= 3
                    assert all(connected(g,mask & ~(1 << v)) for v in range(n+1))
                    stats["bridge+block" if count==1 else "block"] += 1
    return dict(stats)


def check_matching_routes():
    # Each component consists of a prescribed v-to-z arm plus alternatives
    # inside a triangle, with or without a preceding logical bridge.
    # Verify a genuine outside path, including a repeated terminal, and
    # that every crossing cycle uses the two component traversals.
    def edge(e, u, v, role):
        key=frozenset([u,v])
        assert len(key)==2 and key not in e
        e[key]=role
    trials=0
    for leftbridge,rightbridge,repeat,first,second in product((0,1),repeat=5):
        e={}
        for i, bridge, access in [(0,leftbridge,first),(1,rightbridge,second)]:
            a = ("a",i)
            v = ("v",i) if access else a
            u = ("u",i) if bridge else v
            z = ("z",0 if repeat else i)
            b=("b",i)
            c=("c",i)
            if access:edge(e,a,v,"access")
            if bridge:edge(e,v,u,"lead")
            edge(e,u,b,i)
            edge(e,b,c,i)
            edge(e,c,u,i)
            edge(e,b,z,"exit")
        edge(e,("a",0),("a",1),"source")
        if not repeat:edge(e,("z",0),("z",1),"target")
        vertices=sorted(set().union(*e))
        index={v:i for i,v in enumerate(vertices)}
        adj={v:set() for v in vertices}
        for f in e:
            a,b=tuple(f)
            adj[a].add(b)
            adj[b].add(a)
        ct=Counter()
        for x in vertices:
            pending=[(x,)]
            while pending:
                walk=pending.pop()
                for y in adj[walk[-1]]:
                    if y==x and len(walk)>2 and index[walk[1]]<index[walk[-1]]:
                        roles=Counter(e[frozenset([a,b])] for a,b in zip(walk,walk[1:]+(x,)))
                        if roles["source"]:
                            assert roles["target"]==1-repeat
                            assert roles["access"]==first+second
                            assert roles["lead"]==leftbridge+rightbridge
                            assert roles["exit"]==2
                            assert all(roles[i] in [1,2] for i in [0,1])
                            ct["through"]+=1
                        else:
                            assert len(roles)==1
                            ct["inside"]+=1
                    if y not in walk and index[y]>index[x]:
                        pending.append(walk+(y,))
        assert ct==dict(inside=2,through=4)
        trials+=1
    return trials



def check_scale_margins():
    for j in range(1,101):
        xi=Fraction(1,2**j)
        gamma=min(Fraction(1,200),xi/8)
        eta=gamma/12
        assert (2+gamma)*(1-xi)<2-gamma
        assert (2+gamma)*(Fraction(1,2)-eta)>1
        assert (1+gamma/2)*(1-gamma/8)>1
        assert Fraction(4,7)<Fraction(9,10)
    return j


def check_wheels():
    for n in range(2,129):
        perimeter=16*n+1
        lengths={perimeter}
        for k in range(1,n):
            lengths.update([16*k+2,perimeter-16*k+2])
        assert all(v & (v-1) for v in lengths)
    return n-1


if __name__=="__main__":
    for n in range(1,6):
        print("open order",n,"surviving shapes",check_open_sides(n))
    print("two-arm ambient topologies",check_matching_routes())
    print("strict exponent checks",check_scale_margins())
    print("degree-loss wheels",check_wheels())
