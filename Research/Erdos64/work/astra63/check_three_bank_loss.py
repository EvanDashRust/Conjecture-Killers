"""Controls on a branched ring decomposition and an actual strip lift.
See three_bank_loss.md. Standard Python 3.10 or later, with assertions.
"""
from itertools import combinations,product
from check_three_bank_margin import short_graphs, paths, prices


def edge(x,y):
    assert x!=y
    return (min(x,y),max(x,y))


def components(vertices,edges):
    remaining=set(vertices)
    adj={x:set() for x in remaining}
    for x,y in edges:
        if x in remaining and y in remaining:
            adj[x].add(y);adj[y].add(x)
    while remaining:
        start=min(remaining)
        todo=[start]
        remaining.remove(start)
        for x in todo:
            extra=remaining&adj[x]
            todo.extend(extra);remaining-=extra
        yield set(todo)


def ring_model():
    parts=[]
    rings=[]
    joins=[]
    edges=set()
    up={}
    def bag(size):
        v=sum(len(s) for s in parts)
        S=tuple(range(v,v+size))
        parts.append(S)
        if size==4:edges.update(combinations(S,2))
        return len(parts)-1
    def expand(parent,missing,sizes):
        x,y=(parts[parent][i] for i in missing)
        edges.remove(edge(x,y))
        ring=[parent]
        seams=[]
        rid=len(rings)
        for size in sizes:
            child=bag(size)
            up[child]=(rid,parent)
            ring.append(child)
            s=parts[child]
            if size==4:edges.remove(edge(s[0],s[1]))
            seams.append(edge(x,s[0]));x=s[-1] if size==1 else s[1]
        seams.append(edge(x,y))
        edges.update(seams)
        rings.append(ring)
        joins.append(seams)
        return ring[1:]
    root=bag(4)
    a,b,c=expand(root,(0,1),(4,1,4))
    d,e=expand(root,(2,3),(4,4))
    f,g=expand(a,(2,3),(1,4))
    h,=expand(g,(0,3),(4,))
    i,j=expand(c,(1,2),(4,1))
    k,=expand(d,(2,3),(4,))
    V=set().union(*parts)
    assert len(list(components(V,edges)))==1
    assert all(sum(v in z for z in edges) in (2,3) for v in V)
    # Recover every two-cut by literal edge deletion.
    predicted={frozenset(pair) for row in joins for pair in combinations(row,2)}
    for connection in edges:
        assert len(list(components(V,edges-{connection})))==1
    recovered={frozenset(pair) for pair in combinations(edges,2)
               if len(list(components(V,edges-set(pair))))>1}
    assert recovered==predicted
    counts=[]
    targets=(a,b,e,f,h,i,j,k)
    for flags in product([0,1],repeat=len(targets)):
        kept={root}
        for p,flag in zip(targets,flags):
            if flag:
                while p not in kept:
                    kept.add(p)
                    p=up[p][1]
        W=set().union(*(parts[p] for p in kept))
        lifted=[z for z in edges if set(z)<=W]
        units=0
        for B in components(V-W,edges):
            contacts=[x if x in W else y for x,y in edges
                      if (x in W and y in B) or (y in W and x in B)]
            assert len(contacts)==2 and len(set(contacts))==2
            lifted.append(edge(*contacts))
            children=[p for p in up if up[p][1] in kept and parts[p][0] in B]
            assert children and len({up[p][0] for p in children})==1
            units+=len(children)
        assert units==sum(p not in kept and par in kept for p,(_,par) in up.items())
        assert all(len(list(components(W,lifted[:n]+lifted[n+1:])))==1
                   for n in range(len(lifted)))
        assert all(sum(v in x for x in lifted)<=3 for v in W)
        counts.append(units)
    print('ring model sites',len(V),'parts',len(parts),'rings',len(rings),
          'two-cuts',len(predicted),'compressed tests',len(counts))


def strip():
    # Seven-site pieces on two rails. A rung is the preferred incidence.
    K=next(h for h in short_graphs() if len(h)==7 and any(
        min(prices(h,x,y))==3 for x,y in combinations([i for i,d in enumerate(h) if len(d)==2],2)))
    ports=[i for i,a in enumerate(K) if len(a)==2]
    x,y=next((x,y) for x,y in combinations(ports,2) if min(prices(K,x,y))==3)
    z,=set(ports)-{x,y}
    P=7;c=2;E=P*(P+2);W=4*c*P
    D=1<<(P*(2*E+W+P+2)-1).bit_length()
    j=next(i for i in range(2,D+1) if 14*i>=D+E)
    assert 14*(j-1)<D+E<=14*j<D+E+W
    # Side movement is a straight unit seam. The first and last
    # rungs connect the two sites of their respective layer.
    selected=[]
    for r in range(2):
        for u in range(j):
            selected.append((r,u,z if u==0 else x,z if u==j-1 else y))
    selected=selected[:j]+[(r,u,b,a) for r,u,a,b in reversed(selected[j:])]
    menus=[{len(p):p for p in paths(K,a,b)} for r,u,a,b in selected]
    target=D-sum(min(S) for S in menus)
    cycle=[]
    for (r,u,_,_),M in zip(selected,menus):
        assert set(M)==set(range(min(M),max(M)+1))
        use=min(max(M),min(M)+target)
        target-=use-min(M)
        cycle.extend((r,u,v) for v in M[use])
    assert not target and len(cycle)==len(set(cycle))==D
    for (r,u,a),(s,v,b) in zip(cycle,cycle[1:]+cycle[:1]):
        if (r,u)==(s,v):assert b in K[a]
        elif r==s:assert (v-u,a,b) in [(1,y,x),(-1,x,y)]
        else:assert u==v and a==b==z
    print('strip layers',j,'logical visits',2*j,'simple physical lift',D)


if __name__=='__main__':
    assert __debug__
    ring_model()
    strip()
    print('PASS. Structural examples only.')
