"""Exhaustive old and new local path systems on the four explicit replacements."""
from itertools import combinations
from check_density_failure import small, bouquet, count


def paths(G,u,v):
    stack=[(u,)]
    while stack:
        P=stack.pop()
        if P[-1]==v:
            yield P
        else:
            stack.extend(P+(w,) for w in G[P[-1]] if w not in P)


def family(G,B,H):
    # H may be occupied by the exterior alone. Low ports have at most one exit.
    records=[]
    for u,v in combinations(sorted(B),2):
        for P in paths(G,u,v):
            records.append(((u,v),len(P)-1,set(P)))
    systems=[]
    for i,(pair,d,P) in enumerate(records):
        systems.append(((pair,),d,P&H))
        for pair2,d2,Q in records[:i]:
            if P.isdisjoint(Q):
                systems.append((tuple(sorted((pair,pair2))),d+d2,(P|Q)&H))
    return systems


def check(h,B,H,edges):
    labels='abczxywt'
    old={u:{labels[v] for v in S} for u,S in zip(labels,small(labels.index(h)))}
    new={u:set() for u in set(edges)-{' '}}
    for x,y in edges.split():
        assert y not in new[x]
        new[x].add(y)
        new[y].add(x)
    B=set(B)
    H=set(H)
    assert B<=new.keys()
    assert all(len(N)>=3 for v,N in new.items() if v not in B)
    assert all(len(new[v])>=(1 if v in H and v in 'xy' else 2) for v in B)
    assert len(new)<8 or len(new)==8 and len(edges.split())<11
    L=sorted(new)
    count([{L.index(v) for v in new[u]} for u in L])
    source=family(old,B,H)
    target=family(new,B,H)
    for pairing,d,uses in target:
        endpoints=set().union(*pairing)
        ok={pair for pair,D,U in source if D==d and U<=uses and
            set().union(*pair)==endpoints}
        # If there are four ports, the exterior pairs them in one of three ways.
        # To form one cycle, the interior must use a different pairing.
        assert pairing in ok or len(ok)>=2
    print('type',h,'ports',''.join(sorted(B)),'reserved',''.join(sorted(H)) or '-',
          'orders',len(old),len(new),'systems',len(source),len(target))


if __name__=='__main__':
    for h in (2,3):
        G=small(h)
        for u,v in combinations(range(8),2):
            if v not in G[u]:
                assert any(len(P) in (4,8) for P in paths(G,u,v))
        print('eight-site high',h,'all nonedges blocked')
    check('z','xyt','','AB BC AC Ax By Ct Fx Fy Ft')
    check('z','axyt','','AG At Ax FG Fa Fy Gt Gy ax')
    check('c','cxyt','','AF AH Ay FH Fx Gc Gx Gy Ht ct')
    check('c','cxyt','cxy','EF Ex Ey Fc Ft ct')
    G=bouquet(4)
    for i in (3,4):
        for j in range(16):
            if i==j or j in (2,9):  # private p already full next to a high hub
                continue
            S={len(P)-1 for P in paths(G,i,j)}
            if j not in G[i]:
                assert {3,7,15}&S  # forbid chords
                assert {2,6,14}&S  # forbid a two-edge exterior lead
            assert {1,5,13}&S      # forbid three-edge leads even to neighbors
    print('port-to-core chords absent, two-edge leads only to adjacent sites, no three-edge leads')
    for i,j in ((3,4),(4,5),(3,10),(3,11),(4,11)):
        S={len(P)-1 for P in paths(G,i,j)}
        remaining=[d for d in range(1,28) if all((d+s)&(d+s-1) for s in S)]
        print('ports',i,j,'prices',sorted(S),'exterior possibilities through 27',remaining)
        assert not any(d<6 for d in remaining)
        if (i,j) in ((4,5),(4,11)):
            assert 6 not in remaining
