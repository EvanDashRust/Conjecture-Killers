"""Combinatorial endpoint-accounting tests. No asymptotic claims are tested."""
from collections import Counter
from random import Random
rng=Random(6406)
stats=Counter()

def components(adj,active):
    todo=set(active)
    while todo:
        root=todo.pop()
        group={root}
        stack=[root]
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if v in todo:
                    todo.remove(v)
                    group.add(v)
                    stack.append(v)
        yield group

def minimal_cover(spans):
    spans=sorted(set(spans))
    unique=[]
    for l,r in spans:
        if unique and unique[-1][1]>=r:continue
        if unique and unique[-1][0]==l:unique.pop()
        while len(unique)>1 and l<=unique[-2][1]:unique.pop()
        unique.append((l,r))
    return unique

for rep in range(3000):
    n_bands=rng.randrange(2,32)
    pos=rng.randrange(5)
    T=set()
    anchors=set()
    bands=[]
    witnesses=[]
    for i in range(n_bands):
        pos+=rng.randrange(8)
        l=pos
        pos+=rng.randrange(6,60)
        r=pos
        bands.append((l,r))
        anchors.update(range(l,r+1))
        if rng.random()<.65:
            a,b=sorted(rng.sample(range(l+1,r),2))
            witnesses.append((a,b))
            T.update(range(a,b+1))
        for j in range(l+1,r):
            if rng.random()<.2:T.add(j)
    n=pos+rng.randrange(5)+1
    # Ground vertices 0..n-1 form the represented path. Extra sites permit
    # components with nonconsecutive contacts on that path.
    adj=[set() for _ in range(n+n_bands)]
    def edge(x,y):
        if x!=y:
            adj[x].add(y)
            adj[y].add(x)
    for i in range(n-1):edge(i,i+1)
    for u in range(n,n+n_bands):
        for v in rng.sample(range(n),rng.randrange(1,4)):edge(u,v)
    Z={i for i in range(n+n_bands) if rng.random()<.13}
    keep=set(Z)
    for cc in components(adj,set(range(len(adj)))-Z):
        if cc&T:keep|=cc
    assert T<=keep
    for v in keep-Z:assert adj[v]<=keep
    hulls=[]
    for cc in components(adj,keep):
        if not any(u in cc for u,v in witnesses):continue
        hits={v for v in cc if v<n}
        l,r=min(hits),max(hits)
        assert l-1 not in T and r+1 not in T
        hulls.append((l,r))
    reduced=minimal_cover(hulls)
    def edges(spans):return {i for l,r in spans for i in range(l,r)}
    assert edges(hulls)==edges(reduced)
    for color in range(2):
        selected=reduced[color::2]
        assert all(r<s for (l,r),(s,t) in zip(selected,selected[1:]))
        use=Counter()
        gaps=Counter()
        joins=Counter()
        for a,b in selected:
            overlap=[i for i,(l,r) in enumerate(bands) if a<r and b>l]
            assert overlap
            use.update(overlap)
            gaps.update(range(overlap[0],overlap[-1]))
            l=bands[overlap[0]][0]
            r=bands[overlap[-1]][1]
            joins.update(range(a,l))
            joins.update(range(r,b))
        assert max(use.values(),default=0)<=3
        assert max(gaps.values(),default=0)<=1
        assert max(joins.values(),default=0)<=1
        assert not edges(bands).intersection(joins)
        stats['family checks']+=1
        stats['retained hulls']+=len(selected)
        stats['used band occurrences']+=sum(use.values())
    stats['witness intervals']+=len(witnesses)
for k,v in sorted(stats.items()):print(k,v)
