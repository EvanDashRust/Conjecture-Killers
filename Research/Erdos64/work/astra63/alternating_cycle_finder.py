"""Construct a physical dyadic by the three closures. Python, no graph packages.

Input to find_cycle is a list of triangle labels per physical seam; more
precisely triangles and pentagons are ordered tuples of distinct vertex IDs,
and each seam is (triangle vertex, pentagon vertex). It returns vertex IDs
in cyclic order, with the closing edge implicit.
"""
from collections import defaultdict
from itertools import combinations, product


def graph_of(triangles, pentagons, seams):
    adj=defaultdict(set)
    def add(x,y):
        assert x!=y
        adj[x].add(y)
        adj[y].add(x)
    for ring in triangles+pentagons:
        for x,y in zip(ring,ring[1:]+ring[:1]):
            add(x,y)
    for x,y in seams:
        add(x,y)
    assert len(adj)==sum(map(len,triangles+pentagons))
    assert all(len(v)>=3 for v in adj.values())
    return adj


def short_local(adj,sites):
    bag=set(sites)
    def walk(path):
        if len(path) in (4,8) and path[0] in adj[path[-1]]:
            return path
        if len(path)<8:
            for v in sorted((adj[path[-1]] & bag)-set(path)):
                if v<path[0]:
                    continue
                q=walk(path+[v])
                if q: return q
        return None
    for u in sorted(bag):
        q=walk([u])
        if q: return q
    return None


def find_cycle(triangles,pentagons,seams):
    adj=graph_of(triangles,pentagons,seams)
    tri={x:i for i,r in enumerate(triangles) for x in r}
    pent={x:len(triangles)+j for j,r in enumerate(pentagons) for x in r}
    rings=dict(enumerate(triangles+pentagons))
    pairs=defaultdict(lambda:defaultdict(set))
    for u,v in seams:
        pairs[tri[u],pent[v]][u].add(v)
    doubles=defaultdict(list)
    for (a,p), choices in pairs.items():
        if len(choices)>1:
            doubles[p].append(a)
        if sum(map(len,choices.values()))>1:
            hit=short_local(adj,rings[a]+rings[p])
            if hit: return hit,'single pair'
    for p,labels in doubles.items():
        for a,b in combinations(labels,2):
            hit=short_local(adj,rings[a]+rings[b]+rings[p])
            if hit: return hit,'two doubles'
        assert len(labels)<=1
    keep={}
    fused={}
    for a,r in enumerate(triangles):
        options=[sorted(p for aa,p in pairs if aa==a and u in pairs[a,p]) for u in r]
        rep=next((s for s in product(*options) if len(set(s))==3),None)
        if rep is None:
            rep=next(s for s in product(*options) if len(set(s))==2 and
                     all(any(v==p for v in s) or r[next(i for i,z in enumerate(s)
                     if s.count(z)==1)] in choices for (aa,p),choices in pairs.items() if aa==a))
            p=next(z for z in rep if rep.count(z)==2)
            reserved=[u for u,v in zip(r,rep) if v==p]
            thick=next(u for u in r if u not in reserved)
            fused[a]=(p,thick)
        for (aa,p),choices in pairs.items():
            if aa!=a or (a in fused and fused[a][0]==p):
                continue
            if a in fused:
                u=fused[a][1]
            elif p in rep:
                u=r[rep.index(p)]
            else:
                u=min(choices)
            assert u in choices
            keep[a,p]=[(u,v) for v in sorted(choices[u])]
    owner={i:i for i in rings}
    members={i:set(r) for i,r in rings.items()}
    special={}
    for a,(p,thick) in fused.items():
        owner[a]=p
        members[p].update(rings[a])
        r=rings[p]
        occupied=pairs[a,p]
        ports=[min(occupied[u]) for u in rings[a] if u!=thick]
        assert (r.index(ports[0])-r.index(ports[1]))%5 in (2,3)
        special[p]=set(r)-set(ports)
    logical=defaultdict(dict)
    for (a,p),options in keep.items():
        s=owner[a]
        if p in logical[s]:
            hit=short_local(adj,members[s]|members[p])
            assert hit
            return hit,'reciprocal'
        logical[s][p]=('S',[u for u,v in options])
        logical[p][s]=('P',[v for u,v in options])

    def allowed(u,v,w):
        b,x=logical[v][u]
        c,y=logical[v][w]
        if b!=c: return True
        if b=='S': return x[0]!=y[0]
        r=rings[v]
        return any((r.index(i)-r.index(j))%5 in (1,4) or
                   (i!=j and i in special.get(v,()) and j in special.get(v,()))
                   for i in x for j in y)

    def lift(order):
        # At each link the triangle-side endpoint is fixed. A local choice at
        # one region therefore never restricts the opposite region's choice.
        costs={0:[]}
        for j,v in enumerate(order):
            left=logical[v][order[j-1]][1]
            right=logical[v][order[(j+1)%len(order)]][1]
            menu={}
            for s,t in product(set(left),set(right)):
                def paths(path):
                    if path[-1]==t:
                        menu[len(path)]=path
                    else:
                        for k in sorted((adj[path[-1]] & members[v])-set(path)):
                            paths(path+[k])
                paths([s])
            # len(path) includes one outgoing seam per region.
            costs={a+b:prefix+route for a,prefix in costs.items() for b,route in menu.items()}
        for d,path in sorted(costs.items()):
            if d>=4 and d&(d-1)==0:
                assert len(path)==len(set(path))==d
                assert all(y in adj[x] for x,y in zip(path,path[1:]+path[:1]))
                return path
        return None

    s=min(logical)
    path=[s,min(logical[s])]
    while True:
        u,v=path[-2:]
        extensions=[w for w in sorted(logical[v]) if w!=u and allowed(u,v,w)]
        new=next((w for w in extensions if w not in path),None)
        if new is None: break
        path.append(new)
    for j in range(len(path)-2):
        if path[j] in logical[path[-1]]:
            hit=lift(path[j:])
            if hit: return hit,'suffix'
    earlier=[j for j in range(len(path)-2) if path[j] in logical[path[-1]]]
    for i,j in combinations(earlier,2):
        hit=lift(path[i:j+1]+[path[-1]])
        if hit: return hit,'middle'
    raise AssertionError('no physical closure')
