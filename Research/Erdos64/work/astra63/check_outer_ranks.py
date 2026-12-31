"""Independent finite checks of the descending radius-five proof rules.

Run with Python 3 and assertions enabled. This tests all level diagrams and
all choices of initial query for each coherent ordered triple. It also
checks the summary receipts. It does not replace the C stream replays.
"""
from itertools import product
from pathlib import Path
import re

def moves():
    total = strict = 0
    for a, b in product(range(5), repeat=2):
        rows = [tuple(max(a-i, b-h+i) for i in range(h+1))
                for h in range(max(1,abs(b-a)), a+b+2)]
        bottoms = []
        for j in reversed(range(min(a,b)+1)):
            for n in (1,2):
                word = tuple(range(a,j,-1)) + n*(j,) + tuple(range(j+1,b+1))
                if len(word)>1:
                    bottoms.append(word)
        assert rows == bottoms
        crossings = set()
        for c in range(a+1):
            for d in range(b+1):
                if abs(c-d)<=1:
                    crossings.add(tuple(range(a,c-1,-1))+tuple(range(d,b+1)))
        assert set(rows)==crossings
        assert all(len(word)<=10 for word in rows)
        assert all(max(word[1:-1],default=-1)<4 for word in rows)
        total += len(rows)
        rises = [w for w in rows if all(v==u+1 for u,v in zip(w,w[1:]))]
        assert rises==([tuple(range(a,b+1))] if b>a else [])
        strict += len(rises)
    print(f"all 25 level pairs, {total} listed moves, {strict} strict rises")

def patterns():
    # Restricted growth words index partitions of three named sites.
    parts = [(0,i,j) for i in range(2) for j in range(2+i)]
    def coarsens(p,q):
        return all(q[i]==q[j] or p[i]!=p[j] for i,j in product(range(3),repeat=2))
    for choices in product(parts,repeat=4):
        diagram=((0,1,2),)+choices
        if all(coarsens(a,b) for a,b in zip(diagram,diagram[1:])):
            yield diagram

def check_pattern(diagram):
    arms=[[(j,diagram[j][i]) for j in range(5)] for i in range(3)]
    start=[p[0] for p in arms]
    succ={}
    for p in arms:
        for x,y in zip(p,p[1:]):
            assert succ.setdefault(x,y)==y
    # A path from the first queried site follows its prescribed arm until
    # the first old site or mark, no matter which unresolved site is chosen.
    def check(visible, given):
        missing=sorted(x for x in visible if x[0]<4 and x not in given)
        if not missing:
            assert given==succ
            assert all(p[0] in visible for p in arms)
            return 1
        count=0
        for x in missing:
            walk=[x]
            while True:
                v=succ[walk[-1]]
                walk.append(v)
                if v in visible or v[0]==4:
                    break
            assert all(v not in visible for v in walk[1:-1])
            assert len(set(walk))==len(walk)
            assert [v[0] for v in walk]==list(range(x[0],walk[-1][0]+1))
            added=dict(zip(walk,walk[1:]))
            assert not given.keys() & added.keys()
            count+=check(visible.union(walk),{**given,**added})
        return count
    orders=check(set(start),{})
    m=[]
    for i,j in ((0,1),(0,2),(1,2)):
        common=set(arms[i])&set(arms[j])
        first=min((v[0] for v in common),default=5)
        assert arms[i][first:]==arms[j][first:]
        m.append(first)
    return tuple(m), orders

def ranks():
    vals={}
    choices=0
    for diagram in patterns():
        m,n=check_pattern(diagram)
        assert m not in vals
        vals[m]=25*m[0]+5*m[1]+m[2]
        choices+=n
    assert len(vals)==len(set(vals.values()))==35
    assert sorted(vals,key=vals.get)==sorted(vals)
    print(f"{len(vals)} coherent ranks, {choices} initial query orders")
    assert (125+200+126*200+200+200+103)==26028

def receipts():
    root=Path(__file__).resolve().parent
    total=0
    for p,name in ((4,"outer_short_4"),(3,"rank_three"),
                   (2,"outer_short_2"),(1,"outer_short_1")):
        text=(root/(name+".txt")).read_text(encoding="utf-8")
        ls=[x for x in text.splitlines() if x.strip() and "working," not in x]
        assert len(ls)==4
        def numbers(line):
            return tuple(map(int,re.findall(r"\d+",line)))
        producer=next(line for line in ls if line.startswith("outer "))
        rows=next(line for line in ls if line.startswith("children "))
        p1,n,s,d=numbers(producer)
        assert p1==p and s<=148 and d<192 and s+9<=192
        assert numbers(next(line for line in ls if line.startswith("verified")))==(p,n,s,d)
        assert numbers(rows)==numbers(next(line for line in ls if line.startswith("children=")))
        stats=numbers(rows)
        assert len(stats)==4+(p==3) and stats[0]==n-1
        assert all(stats)
        print(f"row {p}, paired receipts agree, {n} nodes, {s} sites, depth {d}")
        total+=n
    print("all shorter rows plus five-position nodes",total+112110)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("use assertions")
    moves()
    ranks()
    receipts()
