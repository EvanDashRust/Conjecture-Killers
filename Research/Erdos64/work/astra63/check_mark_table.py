"""Finite controls for marked_block_payment.md.

Uses no external packages. Checks bridge rules as finite cases, reads the C
alphabet independently, and checks the rooted conditions on some individual
blocks by explicit products (with only score/failure bounds). This does not
repeat the geng search at its full range.
"""
import itertools as it
from pathlib import Path
import re

F = {2, 6, 14, 30}
T = {1, 3, 7, 15}
span = lambda i,j: set(range(i,j+1))
bridge = [
    (0,{1,2}), (0,{1,4,5,6}), (0,span(3,6)), (0,span(5,14)),
    (-1,{1}), (-1,{2,3}), (-1,span(3,5)), (-1,span(4,7)),
    (-1,span(5,9)), (-1,span(6,14)), (-2,set())]
block = [
    (0,span(2,5)), (0,span(4,13)), (-1,{1,2}), (-1,span(2,4)),
    (-1,span(3,6)), (-1,span(4,8)), (-1,span(5,14)), (-2,set())]
symbols = [(1,{0})]+bridge[:3]+block[:2]+bridge[3:]
mask = lambda d: sum(1<<i for i in d)


def threshold(table, profile):
    return max(w for w,d in table if d<=profile)


def codes():
    src = Path(__file__).with_name("block_mark_transfer.c").read_text()
    def values(name):
        return [int(i) for i in re.search(name+r"\[.\] = \{([^}]+)\}",src).group(1).split(",")]
    by_pos = sorted(zip(values("gain"),values("sym")))
    assert by_pos == sorted((w,mask(d)) for w,d in symbols)
    assert list(reversed(sorted(values("gain")))) == values("gain")
    test = values("minus")
    assert sorted(test[:5]) == sorted(mask(d) for w,d in block if w==-1)
    assert sorted(test[5:]) == sorted(mask(d) for w,d in block if w==0)
    print("C alphabet and block thresholds: matched")


def reactions():
    def shift(d):
        return {x+1 for x in d if x<30}
    for w,d in block+bridge:
        assert any(w<=a and c<=d for a,c in symbols)
    for w,d in block:
        assert w <= threshold(bridge,shift(d))
    n1 = n2 = 0
    for w,d in bridge:
        assert w-2 <= threshold(bridge,shift(d))
        if not d & F:
            assert w+1 <= threshold(bridge,shift(d)|{1})
            n1 += 1
        for a,c in bridge:
            if any(i+j in F for i in d for j in c):
                continue
            assert a+w <= threshold(bridge,shift(d|c))
            n2 += 1
    assert threshold(bridge,{1})>=-1
    print("bridge cases, block child / marked continuation / ordered compatible pairs:",
          len(block), n1,n2)


def travel(n,edges,omit=None):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        if omit in (a,b):
            continue
        adj[a].add(b)
        adj[b].add(a)
    paths={(a,b):set() for a in range(n) for b in range(n)}
    for start in range(n):
        def visit(x,used):
            paths[start,x].add(len(used)-1)
            for j in adj[x]-used:
                visit(j,used|{j})
        visit(start,{start})
    return paths


def block_test(n,edges):
    low=[i for i in range(n) if sum(i in e for e in edges)==2]
    paths=travel(n,edges)
    count=0
    for x in range(n):
        avoid=travel(n,edges,x)
        sites=[i for i in low if i!=x]
        for word in it.product(symbols,repeat=len(sites)):
            w=sum(v for v,_ in word)
            if w<=-2:
                continue
            chosen=[(i,d) for i,(_,d) in zip(sites,word) if d]
            profile={j+k for i,d in chosen for j in paths[x,i] for k in d}
            def invalid(test):
                return any(a+b+c in F
                    for ((i,d),(j,e)) in it.combinations(chosen,2)
                    for a in d for b in e for c in test[i,j])
            if not invalid(paths):
                assert w<=threshold(block,profile)
            if not profile&T and not invalid(avoid):
                assert w<=0
            count+=1
    return count


def checks():
    def rim(n):
        return [(i,(i+1)%n) for i in range(n)]
    fixtures=[(3,rim(3)),(5,rim(5)),(6,rim(6)+[(0,2)]),
              (7,rim(7)+[(0,2),(3,5)]),
              (14,[(5,0),(6,1),(7,2),(8,0),(8,3),(9,3),(9,4),
                    (10,0),(10,1),(10,5),(11,1),(11,2),(11,6),
                    (12,2),(12,4),(12,7),(13,3),(13,5),(13,9)])]
    print("independent explicit word tests by fixture:",
          [block_test(n,e) for n,e in fixtures])
    # Failure of charging one per low site, even at one actual exterior site.
    # Two pentagons with a three-edge bridge chain between sites 0 and 5.
    edges=rim(5)+[(5+i,5+j) for i,j in rim(5)]+[(0,10),(10,11),(11,5)]
    marks={2,3,7,8,10,11}
    paths=travel(12,edges)
    allsteps=set().union(*(paths[i,j] for i,j in it.combinations(marks,2)))
    assert allsteps.isdisjoint(F)
    assert len(marks)==6
    print("two pentagons, six mark sites, four unmarked lows, intermark lengths:",
          sorted(allsteps))


if __name__=="__main__":
    codes()
    reactions()
    checks()
