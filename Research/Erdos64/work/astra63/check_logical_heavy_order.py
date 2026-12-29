"""Elementary arithmetic and projection controls for logical_heavy_order."""
from itertools import combinations, product
from random import Random
from check_heavy_slot_quotient import nonbridge


def components(n, edges):
    labels = list(range(n))
    for a,b in edges:
        if labels[a]!=labels[b]:
            old = labels[b]
            labels = [(labels[a] if c==old else c) for c in labels]
    return len(set(labels))


def projection(n, ring_mask, chord_mask):
    ring = [(i,(i+1)%n) for i in range(n)]
    base = [e for i,e in enumerate(ring) if ring_mask>>i&1]
    chords = [e for j,e in enumerate((e for e in combinations(range(n),2)
                                     if e not in ring and e[::-1] not in ring))
              if chord_mask>>j&1]
    E = base+chords
    bridges = [e for j,e in enumerate(E) if j>=len(base) and not nonbridge(E,j)]
    assert len(bridges) <= components(n,base) - 1


def arithmetic(rng):
    # L is the upper ratio p/d on class P. Use gamma=1/g.
    g = rng.randrange(2,51)
    L = rng.randrange(2,251)
    Q = 100*L*g
    good = rng.randrange(1,500000)
    bad = rng.randrange(1,50)
    a = rng.randrange(2,20)
    b = ((2*a+1)*g+g-2)//(g-1)
    assert (b-2*a-1)*g>=b
    joined = good+bad+1
    p = good*b + bad*(Q+1) + joined
    d = good*a + bad + joined
    if p<=L*d and p>=8*L:
        assert good*b*4*L >= p
        assert 20*L*(good*b - 2*g*bad) >= p
        assert g*(good*(b-2*a)-bad-joined) >= good*b-2*g*bad-g

        return 1
    return 0


if __name__ == "__main__":
    assert __debug__
    n=5
    for m,h in product(range(1<<n), repeat=2):
        projection(n,m,h)
    print("five-vertex chord and deletion masks",1<<(2*n))
    rng=Random(1827411)
    for _ in range(3000):
        n=rng.randrange(6,14)
        projection(n,rng.randrange(1<<n),rng.randrange(1<<(n*(n-3)//2)))
    print("larger chord and deletion masks",3000)
    print("qualifying small-ratio arithmetic controls",sum(arithmetic(rng) for _ in range(20000)))
