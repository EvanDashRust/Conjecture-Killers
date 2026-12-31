"""Small direct tests for the terminal-weight and clipped-cycle extensions."""
from collections import Counter
from itertools import combinations
from random import Random


def reach(G, base, blocked):
    found = base & ~blocked
    q = found
    while q:
        y = q & -q
        q -= y
        add = G[y.bit_length()-1] & ~(blocked | found)
        found |= add
        q |= add
    return found


def pieces(G, blocked):
    rest = ((1 << len(G))-1) & ~blocked
    while rest:
        p = reach(G, rest & -rest, blocked)
        rest ^= p
        yield p


def mass(x,w):
    return sum(a for j,a in enumerate(w) if x >> j & 1)


def capacity_one(G, S):
    r = S.bit_count()
    for d in range(1 << len(G)):
        size = d.bit_count()
        if size >= r:
            continue
        t = (d & S).bit_count()
        need = size+1-t
        sums = {0}
        for p in pieces(G,d):
            sums |= {a+(p & S).bit_count() for a in tuple(sums)}
        if any(need <= a <= r-t-need for a in sums):
            return False
    return True


def check_balancer(G, w, C):
    n = len(G)
    total = sum(w)
    T = sum(1 << j for j, v in enumerate(w) if v)
    if not total:
        return
    best = n+1
    solutions = []
    for S in range(1 << n):
        r = S.bit_count()
        if r > best:
            continue
        if any(2*mass(p,w)>total for p in pieces(G,S)):
            continue
        if r < best:
            solutions.clear()
            best = r
        solutions.append(S)
    for S in solutions:
        assert capacity_one(G,S)
        for d in range(1 << n):
            if d.bit_count() < best:
                assert reach(G,S,d) & T
        C["minimum_majority_cuts"] += 1
        if S & ~T:
            C["cuts_using_nonterminals"] += 1


def check_counts(C,rng):
    for m in range(10,100):
        for a in range(3):
            for b in range(3-a):
                assert m-a-b > 0
                C["opposite_side_tests"] += 1
        for _ in range(60):
            w = [rng.randrange(1,3000) for _ in range(m)]
            W = sum(w)
            if max(w) < W/8:
                assert .4*(.5*W-2*max(w)) >= W/10-.00001
                C["weighted_end_losses"] += 1
            w.sort(reverse=True)
            for j in range(0, min(4,m//20+1)):
                if 20*j >= m:
                    continue
                r = 20*j
                cap = w[r]
                capped = [min(a,cap) for a in w]
                assert sum(capped) == sum(w[r:])+r*cap
                assert sum(capped)-10*j*cap >= sum(w[r:])
                C["common_price_caps"] += 1


def main():
    C = Counter()
    rng = Random(64123107)
    for n in range(2,6):
        edges = list(combinations(range(n),2))
        for mask in range(1 << len(edges)):
            G = [0]*n
            for j,(a,b) in enumerate(edges):
                if mask >> j & 1:
                    G[a] |= 1 << b
                    G[b] |= 1 << a
            for w in [[1]*n, [rng.randrange(4) for _ in range(n)]]:
                check_balancer(G,w,C)
            C["all_graphs_through_five"] += 1
    for _ in range(350):
        n = rng.randrange(6,9)
        G = [0]*n
        for a,b in combinations(range(n),2):
            if rng.randrange(2):
                G[a] |= 1 << b
                G[b] |= 1 << a
        w = [rng.choice([0,0,1,2,4]) for _ in range(n)]
        check_balancer(G,w,C)
        C["larger_graphs"] += 1
    check_counts(C,rng)
    for key,value in sorted(C.items()):
        print(key,value)


if __name__ == "__main__":
    main()
