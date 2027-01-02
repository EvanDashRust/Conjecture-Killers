"""Run python -B radial_ap_start_check.py. Finite checks of the port transfer."""
from itertools import permutations, combinations
from fractions import Fraction


def restore_ports():
    count = loops = 0
    for rank in range(1,4):
        for extra in range(4):
            # The first rank starts and last rank ends are used once.
            # Each intermediate portal is both an arrival and departure.
            starts = [("a",i) for i in range(rank)]
            ends = [("d",i) for i in range(rank)]
            mid = [("m",i) for i in range(extra)]
            for images in permutations(ends+mid):
                adj = dict(zip(starts+mid,images))
                reached = []
                for x in starts:
                    v = x
                    while v in adj:
                        v = adj.pop(v)
                    reached.append(v)
                assert set(reached) == set(ends)
                if adj:
                    loops += 1
                    assert set(adj) == set(adj.values())
                count += 1
    print("permuted portal connections / with erased circulation",count,loops)


def opposite():
    count = 0
    for l in range(1,6):
        arms = [[0]+[(k,i) for i in range(l)] for k in (1,2)]
        sites = arms[0][1:-1]+arms[1][1:-1]
        for m in range(min(4,len(sites))+1):
            for visits in permutations(sites,m):
                route = [-1,*visits,0]
                first = route[1]
                chosen = 0 if first in arms[0] else 1
                hit = arms[chosen].index(first)
                new = arms[chosen][:hit]+[first,-1]
                assert len(new)==len(set(new))
                assert set(new)&set(arms[1-chosen]) == {0}
                count += 1
    print("opposite tips after the first hit", count)



def accounting():
    count=0
    for s in range(1,120):
        lam = Fraction(s,1000)
        mu = Fraction(1,10*s)
        delta=min(lam,mu)/101
        nu=lam/2
        assert 1-nu < 1-2*delta < 1-delta
        assert 1-mu < 1-2*delta
        assert 1-nu < 1-lam/4 < 1-delta
        for num in range(1,8):
            assert Fraction(1,4*num)*4*num==1
            assert Fraction(1,2*num)*4*num==2
            count += 1
    print("common scale margins and padded sampling",count)


def laminar():
    count=0
    for k in range(1,8):
        for pos in permutations(range(k)):
            if any(sum(y>p for y in pos[i+1:])>1 for i,p in enumerate(pos)):
                continue
            rank = []
            for i,p in enumerate(pos):
                rank.append(1+max([rank[j] for j in range(i) if pos[j]<p]+[0]))
            assert max(rank)<=2
            for c in (1,2):
                row=[x for i,x in enumerate(pos) if rank[i]==c]
                assert row == sorted(row,reverse=True)
            count += 1
    print("two nonincreasing colors inside a signed bin",count)


if __name__ == "__main__":
    restore_ports()
    opposite()
    accounting()
    laminar()
