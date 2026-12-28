"""Independent finite controls for the two-pairing proof. No outside packages."""
from itertools import combinations,product,permutations
from collections import Counter
from check_fourport_sample import allowed, links

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def line(*vertices):
    return {edge(x,y) for x,y in zip(vertices,vertices[1:])}
base = set(product(range(3),range(3,6)))

def neighbour_map(E):
    d={}
    for x,y in E:
        d.setdefault(x,set()).add(y)
        d.setdefault(y,set()).add(x)
    return d

def verify_k33(G):
    adj=neighbour_map(G)
    assert all(len(r) in (2,3) for r in adj.values())
    B={x for x in adj if len(adj[x])==3}
    assert len(B)==6
    left=set(G);segments={}
    for a in sorted(B):
        for b in adj[a]:
            if edge(a,b) not in left:continue
            route=[a,b]
            while route[-1] not in B:
                x,y=route[-2:]
                (z,)=adj[y]-{x}
                route.append(z)
            pair=edge(route[0],route[-1])
            assert pair not in segments
            P=line(*route)
            assert P <= left
            left-=P; segments[pair]=P
    assert not left and len(segments)==9
    # Degree-three reduced graph on six vertices is K_3,3 iff the
    # neighborhood of one vertex is an independent set.
    x=min(B); L=neighbour_map(segments)[x]
    assert len(L)==3 and {edge(u,v) for u in L for v in B-L}==set(segments)
    return segments, frozenset((frozenset(L),frozenset(B-L)))

def check_ear(G,e,h):
    segments,_=verify_k33(G)
    S=next(A for A in segments.values() if e in A)
    assert h not in S
    # Check an actual simple cycle through the added ear outside the e segment.
    H=G-S-{h}
    adj=neighbour_map(H)
    a,b=h; reach={a}; stack=[a]
    while stack:
        for y in adj[stack.pop()]:
            if y not in reach:reach.add(y);stack.append(y)
    assert b in reach

def subdivide(E,pieces):
    H=set(E)
    for uv,vertices in pieces.items():
        H.remove(uv)
        H|=line(uv[0],*vertices,uv[1])
    return H

def test_fans():
    cases=[(((0,3),(0,4),(0,5)),((1,3),(2,4)),((6,7,8),(0,5,9))),
           (((0,3),(0,4),(1,4)),((0,6),(1,3)),((2,7,8),(4,5,9))),
           (((0,3),(0,4),(1,5)),((0,6),(1,3)),((2,7,8),(4,5,9))),
           (((0,3),(1,4),(2,5)),((0,4),(1,3)),((6,7,8),(2,5,9)))]
    seen=set()
    for ends,omit,classes in cases:
        G=subdivide(base,{e:[i] for i,e in enumerate(ends,6)})|{(6,9),(7,9),(8,9)}
        H=G-set(omit)
        _,two=verify_k33(H)
        assert two==frozenset(map(frozenset,classes))
        for p,q,s in product(permutations(range(3)),permutations(range(3,6)),range(2)):
            def perm(i):return ((p+q)[i]+3*s)%6
            seen.add(frozenset(edge(perm(u),perm(v)) for u,v in ends))
    assert seen==set(map(frozenset,combinations(base,3)))
    print("Three-segment fan table covers",len(seen),"placements")

def ear_test():
    # Unit e on a third segment. Force the specified cross-removal or prefix.
    counts=Counter()
    for a,b in permutations(sorted(base),2):
        ear=(6,7)
        G=subdivide(base,{a:[6],b:[7]})|{ear}
        common=set(a)&set(b)
        rm=[edge(next(iter(common)),7)] if common else [edge(a[0],b[1]),edge(a[1],b[0])]
        for e in sorted(base-{a,b}):
            for cut in rm:
                if cut==e: continue
                H=G-{cut}
                check_ear(H,e,ear)
                B=neighbour_map(H)
                assert len(B[6])==3
                counts["adjacent" if common else "separate"]+=1
    print("Unit e kept, added ear outside new e segment",dict(counts))

def triangle_test():
    # z=0 is prescribed. The marked triangle is 0-8-9. Only choices
    # smoothing z require a triangle bypass after adding the ear.
    counts=Counter()
    for a,b in permutations((3,4,5),2):
        ear=(6,7)
        G=subdivide(base,{(0,t):([8] if t==3 else [9] if t==4 else [])+
                          ([6] if t==a else [7] if t==b else []) for t in (3,4,5)})|{ear}
        first=8 if b==3 else 9 if b==4 else 7
        removed=line(0,7) if first==7 else line(0,first,7)
        H=G-removed
        verify_k33(H)
        rem={3:line(0,9),4:line(0,8),5:line(8,0,9)}[b]
        add={3:line(0,8,9),4:line(0,9,8),5:line(8,9)}[b]
        assert rem<=H
        R=(H-rem)|add
        assert R-G=={(8,9)} or R-G==set()
        check_ear(R,(8,9),ear)
        counts[b]+=1
    print("Triangle-exit reroutes per trimmed leg",dict(counts))

def controls():
    # A square-free pole with strict bipartite deficit and one rigid
    # matching. It still contains an octagon, so is only a scope control.
    g=((4,5),(6,7),(4,6),(5,7),(0,2,7),(0,3,6),(1,2,5),(1,3,4))
    assert allowed(g)
    assert all(len(set(g[u]) & set(g[v]))<2 for u,v in combinations(range(8),2))
    E={edge(i,j) for i,r in enumerate(g) for j in r}
    assert line(4,0,5,3,7,1,6,2,4)<=E
    costs=links(g)
    assert costs==[[6],[4,5],[4,5]]
    min_deficit=min(3*(s.count(1)+s.count(2))-2*sum({s[i],s[j]}=={1,2} for i,j in E)
                    for s in product(range(3),repeat=8) if min(s.count(1),s.count(2))>=2)
    assert min_deficit>=6
    print("Octagon control: prices",costs,"minimum bipartite deficit",min_deficit)
    # Genuine six-site pole with an unavailable third pairing.
    g=((4,5),(2,4),(1,3),(2,5),(0,1,5),(0,3,4))
    assert allowed(g)
    assert all(len(set(g[u])&set(g[v]))<2 for u,v in combinations(range(6),2))
    assert links(g)==[[3,4],[],[3,4]]
    print("Six-site pole:",links(g))

if __name__=="__main__":
    test_fans()
    ear_test()
    triangle_test()
    controls()
