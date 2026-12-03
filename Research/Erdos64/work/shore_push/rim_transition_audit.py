"""Check the interval-or-parity theorem on all marked circuit words through four switches."""
from collections import Counter
from itertools import product


def pair_partitions(slots):
    if not slots:
        yield ()
        return
    first, *rest = slots
    for i, partner in enumerate(rest):
        for remaining in pair_partitions(rest[:i]+rest[i+1:]):
            yield ((first, partner),) + remaining


def connected(pairs, forms, state):
    size = 4 * len(pairs)
    mate = [-1]*size
    for j, (a,b) in enumerate(pairs):
        e,f,g,h = 2*a,2*a+1,2*b,2*b+1
        if not state >> j & 1:
            links = ((e,f),(g,h))
        elif forms >> j & 1:
            links = ((e,g),(f,h))
        else:
            links = ((e,h),(f,g))
        for x,y in links:
            mate[x],mate[y]=y,x
    # A fixed strand joins the exit of each occurrence to the next entry.
    seen = set()
    x = 0
    while x not in seen:
        y = mate[x]
        seen.update((x,y))
        x = (y + (1 if y % 2 else -1)) % size
    return len(seen)==size


for n in range(1,5):
    counts = Counter()
    for pairs in pair_partitions(list(range(2*n))):
        for forms in range(1<<n):
            states=[s for s in range(1<<n) if connected(pairs,forms,s)]
            assert 0 in states
            for weights in product((-1,0,1),repeat=n):
                sums={sum(w for i,w in enumerate(weights) if s>>i&1) for s in states}
                lo,hi=min(sums),max(sums)
                step=1 if len({x%2 for x in sums})>1 else 2
                assert sums==set(range(lo,hi+1,step)), (pairs,forms,weights,sums)
                counts["full" if step==1 else "even-step" if hi>lo else "single"]+=1
    print(n, "switches", sum(counts.values()), "signed/zero-weight cases", dict(counts))
