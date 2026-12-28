"""Finite replay for short spans and the asymmetric comparison table."""
from itertools import combinations, product

def pow2(n):
    return n >= 4 and not(n & (n - 1))

def interlace(a,b):
    i,j = a
    k,h = b
    return i < k < j < h or k < i < h < j

def data(mark, arcs):
    rows = set()
    def walks(cur,start,visited,cost):
        for a,b in list(arcs) + [(i,i+1) for i in range(6)]:
            if cur not in (a,b):
                continue
            other = a+b-cur
            if other == start and len(visited) >= 3:
                mask = tuple(x in visited for x in mark)
                if any(mask):
                    rows.add((mask,cost+b-a))
            elif other not in visited:
                walks(other,start,visited|{other},cost+b-a)
    walks(mark[0],mark[0],{mark[0]},0)
    walks(mark[1],mark[1],{mark[1]},0)
    return rows

def blocked(rows, i, j):
    return any(pow2(c - i*mask[0]-j*mask[1]) for mask,c in rows)

def template(mark, arcs):
    for a,b in ((0,5),(1,6)):
        if (a,b) not in arcs or not all(a<x<b for x in mark):
            continue
        for u,v in ((a,a+3),(b-3,b)):
            if (u,v) in arcs and sum(u<x<v for x in mark) == 1:
                return True
    return False

def run():
    arcs = [(i,j) for i,j in combinations(range(7),2) if j-i in (3,5,6)]
    total = hits = 0
    configs = set()
    for marker in combinations(range(1,6),2):
        if marker[1]-marker[0] == 1:
            continue
        for bits in product((False,True),repeat=len(arcs)):
            chosen = [a for a,t in zip(arcs,bits) if t]
            if any(x in arc for x in marker for arc in chosen):
                continue
            if any(interlace(a,b) for a,b in combinations(chosen,2)):
                continue
            total += 1
            rows = data(marker,chosen)
            assert all(c in (6,10,12) for _, c in rows)
            if all(blocked(rows,i,j) for i,j in [(1,1),(1,2),(2,1)]):
                assert template(marker,chosen)
                hits += 1
                configs.add((marker,tuple(z for z in chosen if z != (0,6))))
    print("short incidence systems", total, "meeting all three rows",hits)
    print("markers and required short ears",sorted(configs))
    tests=0
    for r in (1,2,3,4):
        for l in range(2,50):
            for x in range(1,110):
                # Pay at most two leads when r<=3 and none at four.
                end = 2*x + (1 if r<=3 else 3)
                lo,hi = l+r+x, 2*l+3+end
                assert any(pow2(t) for t in range(lo,hi+1))
                for change in range(r+1):
                    assert l <= l+r-change <= 2*l+3-change <= 2*l+3
                tests += 1
    print("interval budgets",tests)

if __name__ == "__main__":
    assert __debug__
    run()
