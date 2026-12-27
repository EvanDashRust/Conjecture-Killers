"""Finite controls for pair_comparison_limit.md. Python 3 standard library."""
from itertools import combinations, product
from collections import Counter

counts = Counter()


def paths(g,i,j):
    def rec(x,h):
        if x==j:
            yield tuple(h)
        else:
            for y in g[x]:
                if y not in h:
                    yield from rec(y,h+[y])
    yield from rec(i,[i])


def connected(g,omit=None):
    remaining=[i for i in g if i!=omit]
    seen = {remaining[0]}
    todo=list(seen)
    while todo:
        x = todo.pop()
        for y in g[x]:
            if y not in seen and y!=omit:
                seen.add(y)
                todo.append(y)
    return len(seen)==len(remaining)


def adjacency(n,edges):
    g={i:set() for i in range(n)}
    for i,j in edges:
        g[i].add(j)
        g[j].add(i)
    return g


# Check the contact bound against all labelled simple blocks through 5 sites.
for n in range(3,6):
    pairs=list(combinations(range(n),2))
    for vec in product((0,1),repeat=len(pairs)):
        g=adjacency(n,[e for e,x in zip(pairs,vec) if x])
        if any(len(g[i])<2 or not connected(g,i) for i in g):
            continue
        counts['blocks']+=1
        widths={}
        cycles={}
        for i,j in pairs:
            P=list(paths(g,i,j))
            widths[i,j]=max(map(len,P))-min(map(len,P))
            cycles[i,j]=max(len(p)+len(q)-2 for p,q in combinations(P,2)
                            if not (set(p[1:-1]) & set(q[1:-1])))
        for triple in combinations(g,3):
            c=max(widths[q] for q in combinations(triple,2))
            h=max(cycles[q] for q in combinations(triple,2))
            assert h<=3*c
            counts['triples']+=1
            counts['tight_triples']+=h==3*c


def forms(k):
    """Distinct distance matrices of rail trees with marked ends and <=1 loss."""
    allpairs=tuple(combinations(range(k),2))
    seen=set()
    for n in range(1,5):
        for edges in combinations(combinations(range(n),2),n-1):
            g=adjacency(n,edges)
            if not connected(g):
                continue
            leaves={i for i in g if len(g[i])==1}
            for ends in product(g,repeat=k):
                if not leaves.issubset(ends):
                    continue
                loss=sum(len(g[i])==2 and i not in ends for i in g)
                if loss>1:
                    continue
                p={e:next(paths(g,ends[e[0]],ends[e[1]])) for e in allpairs}
                dist={q:len(p[q])-1 for q in p}
                key=tuple(dist[q] for q in allpairs)
                if key in seen:
                    continue
                seen.add(key)
                cuts=Counter()
                for e in edges:
                    A={i for i in range(1,k)
                       if any({a,b}==set(e) for a,b in zip(p[0,i],p[0,i][1:]))}
                    assert A
                    cuts[frozenset(A)]+=1
                # An ordinary vertex cannot be shared by different paired turns.
                paired=set()
                for a,b in combinations(allpairs,2):
                    if not (set(a)&set(b)) and not set(p[a])&set(p[b]):
                        paired.add(tuple(sorted((a,b))))
                yield dist,cuts,paired,loss


for k in (3,4,5):
    forms_k=list(forms(k))
    counts['rail_forms']+=len(forms_k)
    for ix,(d,c,p,l) in enumerate(forms_k):
        for D,C,P,L in forms_k[:ix+1]:
            if l+L>1:
                continue
            splits=c+C
            conflict=any(A&B and A-B and B-A for A,B in combinations(splits,2))
            four=any(a!=b and set(a[0]+a[1])==set(b[0]+b[1]) for a in p for b in P)
            assert conflict==four
            if conflict:
                counts['four_donor_pairs']+=1
                continue
            counts['compatible_pairs']+=1
            assert sum(max(0,v-2) for v in splits.values())<=1
            # Distances and the terminal-stem formula on these pairs.
            def length(i,j):
                if i>j:
                    i,j=j,i
                return d[i,j]+D[i,j]
            for i in range(k):
                a=min(length(i,j)+length(i,h)-length(j,h)
                         for j,h in combinations([x for x in range(k) if x!=i],2))
                B=frozenset([i] if i else range(1,k))
                assert a==2*splits[B]

for key,n in sorted(counts.items()):
    print(key,n)
