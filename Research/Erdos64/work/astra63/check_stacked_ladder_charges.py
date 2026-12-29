"""Finite controls for stacked ladder charges and marked-ear localization."""
from itertools import permutations, product
from random import Random
from check_heavy_slot_quotient import nonbridge


def quotient(order, signs, extra, active):
    # Natives are consecutive rail endpoint labels 0,...,4q-1.
    # Original rail 2i,2i+1 have first endpoints 4i,4i+2.
    q = len(order) // 2
    identify = list(range(4*q))
    for i in active:
        identify[4*i + 2] = 4*i
        identify[4*i + 3] = 4*i + 1
    mark = []
    E = []
    for i in range(q):
        if i in active:
            mark.append((i,len(E)))
            E.append((4*i, 4*i+1))
        else:
            E.extend([(4*i,4*i+1),(4*i+2,4*i+3)])
    for a,b in zip(order,order[1:]+order[:1]):
        E.append((2*a+1-signs[a],2*b+signs[b]))
    E.extend(extra)
    E = [(identify[x],identify[y]) for x,y in E]
    return {i for i,k in mark if nonbridge(E,k)}


def bridge(q, order, signs, extra):
    active = set(range(q))
    non = quotient(order, signs, extra, active)
    assert non == quotient(order, signs, extra, non)
    for j in active-non:
        assert non == quotient(order, signs, extra, active-{j})


def chronology(rng):
    # Offset test for protected rung interiors and long side detours.
    for _ in range(10000):
        B = rng.randrange(11,100)
        t = rng.randrange(20*B,100*B)
        u = t+rng.randrange(-5,6)
        v = t+rng.randrange(-5,6)
        now = t - 8*B
        trace = [now]
        while now < t + 8*B:
            now += rng.randrange(-B//2,B+1)
            trace.append(now)
        j = next(j for j,y in enumerate(trace) if y>=t+2*B)
        i = max(i for i in range(j) if trace[i]<=t-2*B)
        assert min(trace[i:j+1]) >= t-3*B
        assert max(trace[i:j+1]) <= t+3*B
        assert trace[i]<min(u,v)<=max(u,v)<trace[j]


def weaving(rng):
    for _ in range(3000):
        shells = [rng.randrange(20) for _ in range(rng.randrange(5,300))]
        r = rng.randrange(2,9)
        rich = {i for i in set(shells) if shells.count(i) >= r}
        if not rich:
            continue
        idx = [j for j,x in enumerate(shells) if x in rich]
        low,hi = idx[0],idx[-1]
        act = idx[1:-1]
        if act and rng.randrange(2):
            act.pop()
        assert all(low<j<hi for j in act)
        assert all(sum(shells[j]==x for j in act) >= shells.count(x)-3 for x in rich)
        upper = 2*((1<<shells[low])+(1<<shells[hi]))
        assert upper<=4*sum((1<<x)*shells.count(x) for x in rich)/r


if __name__ == "__main__":
    assert __debug__
    count = 0
    for q in range(1,4):
        for order in permutations(range(2*q)):
            if order[0] != 0:
                continue
            for flips in product([0,1], repeat=q):
                signs = [b for f in flips for b in (0,f)]
                bridge(q, order, signs, [])
                count += 1
    print("all small bridge systems", count)
    rng = Random(62927111)
    for _ in range(2000):
        q = rng.randrange(1,10)
        order = list(range(2*q))
        rng.shuffle(order)
        signs = [rng.randrange(2) for _ in order]
        extra = [(rng.randrange(4*q),rng.randrange(4*q)) for _ in range(rng.randrange(q+1))]
        bridge(q,order,signs,extra)
    print("random exteriors",2000)
    chronology(rng)
    print("window localizations",10000)
    weaving(rng)
    print("mixed shell use",3000)
