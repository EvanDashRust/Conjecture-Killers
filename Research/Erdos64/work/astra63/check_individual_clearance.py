"""Small finite controls for individual_clearance.md. Standard library only."""
from itertools import combinations,permutations,product

def connected(edges):
    graph={}
    for x,y in edges:
        graph.setdefault(x,[]).append(y)
        graph.setdefault(y,[]).append(x)
    assert all(len(g)==2 for g in graph.values())
    visited=set()
    todo=[next(iter(graph))]
    while todo:
        a=todo.pop()
        if a not in visited:
            visited.add(a)
            todo.extend(graph[a])
    return len(visited)==len(graph)

def pieces():
    chains=0
    pairs=0
    for n in range(5,19):
        pts=list(range(n))
        def arc(p,l):
            return [(p+j)%n for j in range(l+1)]
        spans=[arc(j,i) for j in pts for i in range(2,n//2+1)]
        for y in pts:
            eligible=[I for I in spans if y in I[1:-1]]
            for I,J in combinations(eligible,2):
                use=(I[0],I[-1],J[0],J[-1])
                if len(set(use))==4 and sum(x in I[1:-1] for x in use[2:])==1:
                    continue
                assert set(I)<=set(J) or set(J)<=set(I)
                chains+=1
            for I in eligible:
                for x,z in combinations(sorted(set(pts)-set(I[1:-1])),2):
                    left=arc(x,z-x)
                    gaps=[left,arc(z,x+n-z)]
                    for gap in gaps:
                        if y in gap:continue
                        assert not set(gap)&set(I[1:-1])
                        if {x,z}=={I[0],I[-1]}:continue
                        old={(j,(j+1)%n) for j in pts}
                        for P in (I,gap):
                            for edge in zip(P,P[1:]):old.remove(edge)
                        new=list(old)+[(I[0],n),(n,I[-1]),(x,y),(y,z)]
                        assert connected(new)
                        pairs+=1
    print('nested intervals and one-label comparisons',chains,pairs)

def residues():
    total=0
    for W in range(2,300,2):
        u=W
        while u%2==0:u//=2
        for a in range(u):
            for e in (1,2):
                assert {((a+e*j)%u) for j in range(u)}==set(range(u))
                total+=1
    print('adjustable odd-part tests',total)

if __name__=='__main__':
    assert __debug__
    pieces()
    residues()
