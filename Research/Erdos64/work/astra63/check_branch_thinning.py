"""Controls for branch_thinning.md with actual assignments. Python 3.10+."""
from collections import Counter
from itertools import combinations,permutations,product


def assign(lines,ordering):
    keep = set(ordering)
    sizes = [len(row) for row in lines]
    at = {a:[i for i,R in enumerate(lines) if a in R] for a in keep}
    assert all(len(at[a])>=3 and all(len(lines[i])<len(at[a]) for i in at[a]) for a in keep)
    for x in ordering:
        if all(sizes[i]>2 for i in at[x]):
            keep.remove(x)
            for i in at[x]:
                sizes[i]-=1
    assert keep and all(s>=2 for s in sizes)
    assert all(any(sizes[i]==2 for i in at[x]) for x in keep)
    # Alternating flow paths for lower quotas of three. Each incidence has
    # unit capacity, each middle has room for two distinct retained branches.
    selected = [set() for row in lines]
    def augment(x,seen):
        for i in at[x]:
            if i in seen or x in selected[i]:
                continue
            seen.add(i)
            if len(selected[i])<2:
                selected[i].add(x)
                return True
            for y in sorted(selected[i]):
                if augment(y,seen):
                    selected[i].remove(y)
                    selected[i].add(x)
                    return True
        return False
    for x in sorted(keep):
        for _ in range(3):
            assert augment(x,set())
    for i,L in enumerate(selected):
        L.update(sorted(lines[i]&keep-L)[:2-len(L)])
        assert len(L)==2 and L<=lines[i]&keep
    assert all(sum(x in R for R in selected)>=3 for x in keep)
    return tuple(tuple(sorted(R)) for R in selected)


def affine():
    # Order-three plane: nine branches, twelve distinct triple middles.
    P = set(product(range(3),repeat=2))
    return [{3*x+y for x,y in P if x==a} for a in range(3)] + [
        {3*x+y for x,y in P if (y-m*x)%3==b} for m,b in P]


def physical(lines,chosen):
    assert len(set(chosen))==len(chosen)
    n = len(lines)
    def loops(start,v,path):
        for i,e in enumerate(chosen):
            if v not in e:
                continue
            w = sum(e)-v
            if w==start and len(path) in (4,8):
                yield path
            elif w>start and w not in path:
                yield from loops(start,w,path+(w,))
    for a in sorted(set().union(*chosen)):
        for vertices in loops(a,a,(a,)):
            route = []
            for x,y in zip(vertices,vertices[1:]+vertices[:1]):
                i = chosen.index(tuple(sorted((x,y))))
                assert {x,y} <= lines[i]
                route.extend([x,n+i])
            assert len(set(route))==len(route)==2*len(vertices)
            return len(route)
    raise AssertionError("expected a dyadic in this small fixture")


if __name__ == "__main__":
    lines = affine()
    assert len(lines)==12 and len({tuple(sorted(p)) for L in lines for p in combinations(L,2)})==36
    assert all(sum(x in R for R in lines)==4 for x in range(9))
    assert len(lines)>9
    choices = {assign(lines,list(order)+sorted(set(range(9))-set(order)))
               for order in permutations(range(9),3)}
    print("Initial triple count 12 exceeds total capacity 9")
    print("Distinct thinnings",len(choices),"lifted cycle lengths",
          sorted(Counter(physical(lines,Q) for Q in choices).items()))
    tests=0
    for k in range(2,7):
        for n in range(k+2,k+5):
            extra=[set(p) for p in combinations(range(n),k)]
            for s in range(n):
                assign(extra,[(x+s)%n for x in range(n)])
                tests+=1
    print("Further pure incidence assignments",tests)
