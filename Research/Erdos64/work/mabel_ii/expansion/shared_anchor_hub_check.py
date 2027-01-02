"""Run python -B shared_anchor_hub_check.py. Standard library only."""
from itertools import combinations, product
from fractions import Fraction
from random import Random


def classify(size, rich):
    # All endpoints here are bin numbers. The rich predicate represents
    # a five-member matching. Outside crossings have capacity at most one.
    if not rich:
        return []
    a,b = min(rich, key=lambda edge: edge[1]-edge[0])
    interior = list(range(a+1,b))
    for x in interior:
        for y in range(size):
            if x == y:
                continue
            e = tuple(sorted((x,y)))
            if a <= y <= b:
                assert e not in rich
            else:
                assert (a < x < b < y) or (y < a < x < b)
    return interior


def tests():
    count = steps = 0
    for n in range(3,8):
        edges = [(i,j) for i,j in combinations(range(n),2) if j-i >= 2]
        for mask in range(1<<len(edges)):
            rich = {p for j,p in enumerate(edges) if mask >> j & 1}
            steps += len(classify(n,rich))
            count += 1
    print("Bin choices",count,"tested interior bins",steps)


def costs():
    checks = 0
    for A,R,inv,slack in product((1,7,128,541), (3,50,100003),
                                 (5,8,17,257,2001), (1,3,1000001)):
        # Extremal budgets permitted by both hypotheses.
        m = 10**16*A**3*R*inv**4*slack
        err = m//(inv*10**16*A**3)
        d = Fraction(m,1000*A*inv)
        width = int(d)+1
        H = (m+width)//width
        assert H <= 2000*A*inv
        B0 = 5*H*H
        rounds = m//(inv*10000*A*R)
        Z = (B0 + rounds)*R
        B = 2*(B0 + rounds)
        assert B0*R*10**9*A*inv**2 <= 2*m
        assert A*(err+Z+B+2+2*(d+1)) < Fraction(m,10*inv)
        assert m//inv-2*(d+1)-B-2 > Fraction(m,2*inv)
        assert (Z+R)*inv < m
        assert Fraction(rounds,inv+1)-B0 > Fraction(rounds,4*inv)
        checks += 1
    print("Rounded budget cases",checks)


def blocker():
    rng = Random(8910)
    arms = 0
    for _ in range(200):
        # Synthetic intersecting ears. A selected support includes both
        # tips and all variable sites. Test the maximality implication.
        sets = []
        for j in range(50):
            support = set(rng.sample(range(200,225),3))
            ends = {rng.randrange(5),rng.randrange(50,55)}
            sets.append((support,ends))
        used = set()
        for S,E in sets:
            if not (S|E) & used:
                used.update(S|E)
        for S,E in sets:
            if S.isdisjoint(used):
                assert E & used
                arms += 1
    print("Maximal-cover forced endpoint tests",arms)


if __name__ == "__main__":
    tests()
    costs()
    blocker()
