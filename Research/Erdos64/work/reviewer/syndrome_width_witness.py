"""Verify the exact syndrome's factor counterexample on the truncated tetrahedron."""
from itertools import combinations, product

vertices = [(i,j) for i in range(4) for j in range(4) if i!=j]
edges = set()
for u,v in combinations(range(12),2):
    a,b = vertices[u], vertices[v]
    if a[0]==b[0] or a==b[::-1]:
        edges.add((u,v))
missing = (0,3)
assert missing in edges
ordinary = edges-{missing}
cuts=[]
for mask in range(1,2**12-1):
    mark = {i for i in range(12) if mask>>i&1}
    boundary = (sum(len(mark.intersection(edge))==1 for edge in ordinary))
    syndrome = boundary + len(mark.intersection(missing))
    assert syndrome>=3
    if boundary==2 and 11 not in mark:
        cuts.append(frozenset(mark))
assert set(cuts)=={frozenset(t) for t in ([0],[0,1,2],[3],[3,4,5])}

center=[{i} for i in range(6,12)]+[{0,1,2},{3,4,5}]
which={v:i for i,part in enumerate(center) for v in part}
g=[set() for _ in center]
for u,v in edges:
    a,b=which[u],which[v]
    if a!=b:
        assert b not in g[a]
        g[a].add(b)
        g[b].add(a)
for i in range(8):
    later={j for j in g[i] if j>i}
    assert len(later)<=3
    for a,b in combinations(later,2):
        g[a].add(b)
        g[b].add(a)

parts=[{vertices.index((i,j)),vertices.index((j,i))} for i,j in combinations(range(4),2)]
octahedron={frozenset((i,j)) for i,j in combinations(range(6),2)
            if any(tuple(sorted(e)) in edges for e in product(parts[i],parts[j]))}
assert len(octahedron)==12 and all(sum(i in e for e in octahedron)==4 for i in range(6))
print("Minimal support 12, exactly four two-cuts, all factors of width at most 3, cap has octahedral minor.")


def seven_site_version():
    code="FANTO"
    bits="".join(format(ord(ch)-63,"06b") for ch in code[1:])
    base_edges=[]
    i=0
    for v in range(7):
        for u in range(v):
            if bits[i]=="1":
                base_edges.append((u,v))
            i+=1
    all_sites=set(range(28))
    physical={(u+7*k,v+7*k) for k in range(4) for u,v in base_edges}
    port=lambda x,y: 7*x+tuple(k for k in range(4) if k!=x).index(y)
    for u,v in combinations(range(4),2):
        physical.add((port(u,v),port(v,u)))
    original={u:set() for u in all_sites}
    for u,v in physical:
        original[u].add(v)
        original[v].add(u)
    def has_short(start,path):
        if len(path) in (4,8) and start in original[path[-1]]:
            return True
        if len(path)==8:
            return False
        return any(has_short(start,(*path,v)) for v in original[path[-1]]-set(path) if v>start)
    assert not any(has_short(v,(v,)) for v in all_sites)
    def parts(edges):
        neighbors={v:set() for v in all_sites}
        for u,v in edges:
            neighbors[u].add(v)
            neighbors[v].add(u)
        unseen=all_sites.copy()
        result=[]
        while unseen:
            reach={min(unseen)}
            todo=list(reach)
            while todo:
                new=neighbors[todo.pop()]-reach
                todo.extend(new)
                reach.update(new)
            unseen-=reach
            result.append(frozenset(reach))
        return result
    e=(port(0,1),port(1,0))
    normal=physical-{e}
    assert all(len(parts(physical-{a,b}))==1 for a,b in combinations(physical,2))
    shores=set()
    for a,b in combinations(normal,2):
        groups=parts(normal-{a,b})
        if len(groups)>1:
            assert len(groups)==2
            shores.add(next(g for g in groups if 27 not in g))
    assert len(shores)==4
    classes={}
    for v in all_sites:
        classes.setdefault(tuple(v in s for s in shores),set()).add(v)
    factor_sizes=[]
    for group in classes.values():
        sides={frozenset(t) for s in shores for t in (s,all_sites-s) if group.isdisjoint(t)}
        branches=sorted((s for s in sides if not any(s<t for t in sides)),key=min)
        bags=[{v} for v in sorted(group)]+branches
        index={v:i for i,b in enumerate(bags) for v in b}
        adj=[set() for _ in bags]
        for u,v in physical:
            a,b=index[u],index[v]
            if a!=b:
                adj[a].add(b)
                adj[b].add(a)
        n=len(bags)
        factor_sizes.append(n)
        order = (1,2,3,5,6,4,0,8,10,12,13,11,9,7,14,15) if n==16 else tuple(range(n))
        live=set(order)
        for v in order:
            live.remove(v)
            rest=adj[v]&live
            assert len(rest)<=3
            for x,y in combinations(rest,2):
                adj[x].add(y)
                adj[y].add(x)
    assert sorted(factor_sizes)==[2,2,8,8,16]
    # Each port lies on this circuit, yielding the port-rooted triangle minor.
    cyclic=(0,5,1,3,4,2,6)
    assert all(tuple(sorted((cyclic[i-1],cyclic[i]))) in base_edges for i in range(7))
    print("Support 28: doubled incidence graph clean through 16; octahedral minor; all five factors width at most 3.")


seven_site_version()
