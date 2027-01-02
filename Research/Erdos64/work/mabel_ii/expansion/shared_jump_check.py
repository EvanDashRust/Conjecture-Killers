"""Run python -B shared_jump_check.py. No external packages are needed."""

from itertools import combinations, product


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1,len(items)):
        for rest in matchings(items[1:j]+items[j+1:]):
            yield ((items[0],items[j]),) + rest


RETAIN = ((2,3),(4,5))
LOOSE = ((1,2),(3,4),(5,6))


def connected(m):
    reach = {1}
    for _ in range(6):
        for a,b in m+RETAIN:
            if a in reach or b in reach:
                reach.update((a,b))
    return len(reach) == 6


def ranks(edges):
    tips = sorted(x for e in edges for x in e)
    assert len(tips) == len(set(tips)) == 6
    return tuple(sorted((1+tips.index(i),1+tips.index(j)) for i,j in edges))


def order_trials():
    all_m = list(matchings(tuple(range(1,7))))
    good = [m for m in all_m if connected(m)]
    assert len(all_m) == 15 and len(good) == 8
    for m in all_m:
        assert connected(m) == not_any((2,3) in m,(4,5) in m,(1,6) in m)
        if all(edge not in m for edge in LOOSE):
            for a,b in combinations(m,2):
                assert any({i,j} == {p,q} for i in a for j in b for p,q in LOOSE)
    orders = 0
    for inner_left, forward, inner_right in product((False,True), repeat=3):
        x,u = (0,1) if inner_left else (1,0)
        s,t = (2,3) if forward else (3,2)
        v,z = (4,5) if inner_right else (5,4)
        m = ranks(((x,s),(t,z),(u,v)))
        expected = (inner_left and inner_right) if forward else (inner_left or inner_right)
        assert connected(m) == expected
        orders += 1
    print("Perfect matchings",len(all_m),"connected",len(good),"three-list orders",orders)
    return good


def not_any(*flags):
    return not any(flags)


def lifts(good):
    count = subgap = 0
    end = 17
    for pts in combinations(range(1,end),6):
        p = (0,) + pts
        F = sum(p[y]-p[x] for x,y in LOOSE)
        for m in good:
            spans = [p[b]-p[a] for a,b in m]
            if min(spans) < 2:
                continue
            costs = [min((a+2*b)%3+1, s-1) for (a,b),s in zip(m,spans)]
            D = [[] for i in range(end+1+sum(c-1 for c in costs))]

            def edge(a,b):
                assert b not in D[a] and a != b
                D[a].append(b)
                D[b].append(a)

            for a,b in ((0,p[1]),(p[2],p[3]),(p[4],p[5]),(p[6],end)):
                for i in range(a,b):
                    edge(i,i+1)
            new = end+1
            for (a,b),c in zip(m,costs):
                q = [p[a]] + list(range(new,new+c-1)) + [p[b]]
                new += c-1
                for i,j in zip(q,q[1:]):
                    edge(i,j)
            seen = {0}
            pos = 0
            while pos != end:
                choices = set(D[pos])-seen
                assert len(choices) == 1
                pos = choices.pop()
                seen.add(pos)
            assert all(not nbs or v in seen for v,nbs in enumerate(D))
            assert end-(len(seen)-1) == F-sum(costs)
            count += 1
            if min(spans) > F:
                for (i,j),(k,l) in combinations(m,2):
                    assert min(abs(p[s]-p[t]) for s in (i,j) for t in (k,l)) <= F
                subgap += 1
    print("Simple subdivided lifts",count,"short omitted sum",subgap)


def examples():
    count = witnesses = 0
    for q in range(4,21):
        star = {(0,y) for y in range(q,2*q+1)}
        sharp = star | {(x,3*q) for x in range(q+1)} | {(q,y) for y in range(2*q,3*q+1)}
        pure = star | {(x,3*q-x) for x in range(q+1)}
        for arcs in (sharp,pure):
            assert {u for e in arcs for u in e} == set(range(3*q+1))
            assert all(j-i>=q for i,j in arcs)
            for (i,j),(u,v) in combinations(sorted(arcs),2):
                if i < u and j < v:
                    assert u+v-i-j >= q
            bad = 0
            for triple in combinations(sorted(arcs),3):
                tips = sorted(x for e in triple for x in e)
                if len(set(tips)) != 6:
                    continue
                count += 1
                g = sum(tips[j]-tips[j-1] for j in (1,3,5))
                if g < q and connected(ranks(triple)):
                    bad += 1
            assert (bad > 0) == (arcs == sharp)
            witnesses += bad
        for extra, step in (((q,3*q),q+1),((2*q,3*q),2*q-1)):
            tri = ((0,step),(1,3*q-1),extra)
            assert connected(ranks(tri))
            assert sum(b-a for a,b in zip(*[sorted(x for e in tri for x in e)[j::2]
                                          for j in (0,1)])) == 3 < q
    print("Strict triples in grid examples",count,"star-only obstructions",witnesses)


def inequalities():
    cases = 0
    for q in (8,13,16,21,27):
        for r in range(1,q):
            for d in range(1,(r-1)//4+1):
                for t in range(3*r//4+1,r):
                    for z,v in product(range(t,q+1),range(r-d,q+1)):
                        if z == v:
                            continue
                        assert d+r-t+abs(z-v) < q
                        cases += 1
            for V in range(r+1,q):
                if V+r >= q:
                    continue
                for x in range(r+1):
                    for u in range(q+1):
                        if abs(u-x) < q-V:
                            continue
                        assert u > x
                        if u >= x+V:
                            assert 2*u >= q
                            cases += 1
    print("Plateau and reflected separation inequalities",cases)


if __name__ == "__main__":
    lifts(order_trials())
    examples()
    inequalities()
