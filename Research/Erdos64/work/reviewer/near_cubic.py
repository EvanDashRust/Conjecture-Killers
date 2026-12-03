"""Check the one-column deletion extension on deterministic random examples."""
from random import Random
from cage_parity import solve


def sample(m, rng):
    rows = [set() for _ in range(m)]
    for _ in range(3):
        p=list(range(m))
        rng.shuffle(p)
        while any(v in rows[i] for i,v in enumerate(p)):
            rng.shuffle(p)
        for i,v in enumerate(p):
            rows[i].add(v)
    high=rng.randrange(m)
    new=rng.choice(sorted(set(range(m))-rows[high]))
    rows[high].add(new)
    return rows,high


def reduce_graph(rows,high,removed):
    m=len(rows)
    trimmed=[row-{removed} for row in rows]
    assert all(len(r)<=3 for r in trimmed)
    for e in [0]+[1<<i for i in range(m)]:
        for x in solve(trimmed,e):
            if not x or x>>removed&1:
                continue
            degrees={v:0 for v in range(m) if x>>v&1}
            for i,row in enumerate(trimmed):
                active=sorted(row&degrees.keys())
                if e==1<<i:
                    assert len(active) in (1,3)
                    active.pop()
                if active:
                    assert len(active)==2
                    a,b=active
                    degrees[a]+=1
                    degrees[b]+=1
            assert min(degrees.values())>=2
            assert list(degrees.values()).count(2)<=1
            assert 3*len(degrees)<=2*m+1 and len(degrees)<m
            return
    raise AssertionError("no permitted support")


if __name__=="__main__":
    rng=Random(20261129)
    trials=0
    for m in range(4,30):
        for _ in range(10):
            rows,h=sample(m,rng)
            for c in rows[h]:
                reduce_graph(rows,h,c)
                trials+=1
    print(trials,"column deletion cases passed")
