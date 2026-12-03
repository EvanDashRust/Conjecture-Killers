"""Fixed-rim obstruction and existential rerouting in a one-high graph."""
from itertools import combinations
from collections import Counter
from odd_toggle import circuits


rim=list(range(11))
left=list(range(11,16))
right=list(range(16,21))
edges=[(1,10)]
for ring in (rim,left,right):
    edges.extend(zip(ring,ring[1:]+ring[:1]))
edges.extend(zip(left,(0,2,3,4,5)))
edges.extend(zip(right,(0,6,7,8,9)))
graph=[set() for v in range(21)]
for a,b in edges:
    graph[a].add(b)
    graph[b].add(a)


def deletion_counts(k):
    counts=Counter()
    for removed in combinations(range(21),k):
        unseen=set(range(21))-set(removed)
        num=0
        while unseen:
            num+=1
            stack=[unseen.pop()]
            while stack:
                nbr=graph[stack.pop()]&unseen
                unseen-=nbr
                stack.extend(nbr)
        counts[num]+=1
    return counts


def inspect():
    ed,cs=circuits(graph)
    bit=lambda a,b:1<<ed.index(tuple(sorted((a,b))))
    def circuitmask(vertices):
        return sum(bit(a,b) for a,b in zip(vertices,vertices[1:]+vertices[:1]))
    old,new,other=map(circuitmask,(rim,[0,1,10],right))
    first_path=[0,11,12,2,3,4,5,6,17,16,20,9,10]
    alt_path=[0,11,15,14,13,12,2,3,4,5,6,17,16,20,9,10]
    def works(f,c,d):
        return all(f^q in cs for q in (0,c,d,c^d))
    for a,b in zip(left,left[1:]+left[:1]):
        e=bit(a,b)
        assert not any(works(f,old,other) for f in cs if f&e)
        assert any(f&e and works(f,new,other) for f in map(circuitmask,(first_path,alt_path)))
    odd=[(c,vs) for c,vs in cs.items() if c.bit_count()%2]
    disjoint=[(c,d,vc|vd) for (c,vc),(d,vd) in combinations(odd,2) if not vc&vd]
    summary=Counter()
    for u,v in ed:
        e=bit(u,v)
        pairs=[(c,d) for c,d,mask in disjoint if not mask&((1<<u)|(1<<v))]
        witnesses=[f for f in cs if f&e]
        key=(bool(pairs),any(works(f,c,d) for c,d in pairs for f in witnesses))
        summary[key]+=1
    print('Deletion counts',[dict(deletion_counts(k)) for k in (1,2,3)])
    print('Edge counts by (qualifying pair exists, successful pair exists)',dict(summary))
    print('Available physical cycle lengths',sorted({c.bit_count() for c in cs}))


if __name__=='__main__':
    inspect()
