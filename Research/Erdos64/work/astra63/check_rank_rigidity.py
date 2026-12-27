"""Independent finite controls for the protected-rank argument."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

assert __debug__
tot = Counter()


def reaches(d, gone):
    last = 1 << d
    step = sum(1 << (1 << j) for j in range(d))
    v = 1
    for i in range(last):
        if v >> i & 1:
            v |= (step << i) & ~gone
    return (v >> last) & 1


def batches(d):
    return [list(range(1<<j,1<<d,2<<j)) for j in range(d)]


def ends(d):
    return {frozenset(a) for a in ([z[0] for z in batches(d)],
                                    [z[-1] for z in batches(d)])}


def cuts():
    for d in range(1,7):
        found = set()
        for trial in product(*batches(d)):
            mask = sum(1 << i for i in trial)
            if not reaches(d,mask):
                found.add(frozenset(trial))
            tot["one-per-batch cuts"] += 1
        assert found == ends(d)
        for z in batches(d):
            assert reaches(d, sum(1<<j for j in range(1,1<<d) if j not in z))
    for d in range(3,22):
        a = 1 << (d-1)
        x = [1]+[(1<<j)-1 for j in range(2,d+1)]+[a*2]
        y = [1,a+1]+[a+(1<<j) for j in range(1,d)]
        for z in (x,y):
            assert all(b>a and ((b-a)&(b-a-1))==0 for a,b in zip(z,z[1:]))
        assert set(x[1:-1]).isdisjoint(y[1:-1])
        assert not (set(x[1:-1]+y[1:-1]) & next(S for S in ends(d) if 1 in S))


def repair():
    for n in range(1,5):
        options = [(i,) for i in range(n)]+list(combinations(range(n),2))
        for k in range(0,7):
            for tips in combinations_with_replacement(options,k):
                c = list(range(n))
                for opt in tips:
                    if len(opt)==2:
                        u,v = c[opt[0]],c[opt[1]]
                        c = [u if r==v else r for r in c]
                possible = set()
                for choices in product(*tips):
                    m = 0
                    for x in choices:
                        m ^= 1 << x
                    possible.add(m)
                for mask in range(1<<n):
                    odd = 0
                    for j,a in enumerate(c):
                        if mask >> j & 1:
                            odd ^= 1 << a
                    for opt in tips:
                        odd ^= 1 << c[opt[0]]
                    assert (not odd)==(mask in possible)
                    tot["link feasibility"] += 1


def routes(d):
    out = []
    last = 1 << d
    def visit(j,path):
        if j==last:
            out.append(frozenset(path))
            return
        for a in range(d):
            k = j + (1<<a)
            if k<=last:
                visit(k,path+[k] if k<last else path)
    visit(0,[])
    return sorted(out,key=len)


def rank(edges):
    parts = list(range(3))
    total = 0
    for (a,b),_ in edges:
        u,v = parts[a],parts[b]
        if u==v:
            total+=1
        else:
            parts = [u if z==v else z for z in parts]
    return total

def check_graphs():
    # A chain of suppressed inserted pairs with both ends on old trees
    # contributes one edge when every pair of the chain is retained.
    # A chordless inserted-only cycle can be modeled by a loop here.
    for d in (2,3):
        tests = routes(d)
        positions = list(range(1,1<<d))
        variants = [()] + list(combinations(positions,2))
        for together in variants:
            groups = [frozenset([j]) for j in positions if j not in together]
            if together:
                groups.append(frozenset(together))
            for assignments in product((None,(0,0),(1,1),(0,1)),repeat=len(groups)):
                edges = [(pair,g) for pair,g in zip(assignments,groups) if pair is not None]
                if rank(edges)!=d:
                    continue
                tot["rank equality candidates"] += 1
                if not all(rank([(e,g) for e,g in edges if g<=t]) for t in tests):
                    continue
                tot["all splits obstructed at rank equality"] += 1
                active = [h for i,h in enumerate(edges) if rank(edges[:i]+edges[i+1:])<d]
                if d>=3:
                    assert all(a==b and len(g)==1 for (a,b),g in active)
                    assert frozenset(next(iter(g)) for _,g in active) in ends(d)
                elif any(len(g)>1 for _,g in active):
                    tot["two-batch alternatives"] += 1
    assert tot["two-batch alternatives"] > 0


cuts()
repair()
check_graphs()
for k in sorted(tot):
    print(k,tot[k])
print("All checks passed")
