"""Local arithmetic checks. No full expansion or upstream theorem is tested."""
from itertools import product


def power(lo, hi):
    return (1 << (max(4, lo) - 1).bit_length()) <= hi


def charge(k):
    return 1 - 3*k//2


def check_bands():
    count = 0
    for a,c,d,g in product(range(1,129),range(1,8),range(1,129),range(-3,4)):
        if 2*d+g < d or power(a+1+d, 2*a+c+1+2*d+g):
            continue
        assert c == 1 and g == -3
        assert (a+d) & (a+d-1) == 0
        count += 1
    return count


def test_four():
    table = set()
    for j in range(3):
        low1,low2 = charge(1+j),charge(3-j)
        for m,n,c in product(range(low1,5),range(low2,5),range(1,7)):
            assert m+n+2 >= -2
            if c-1+m+n > -3:
                continue
            table.add((j,m,n,c))
            assert m < charge(j) and n < charge(2-j)
            if j == 1:
                assert max(m,n) < 0
            else:
                assert {m,n} == {-3,0} and c == 1
            assert c-1+m+n in (-3,-4)
    return sorted(table)


def check_ratio():
    pairs = [(a,b) for a,b in product(range(33), repeat=2)
             if 2*max(a,b) <= 3*min(a,b)]
    count = 0
    for (dx,dy),(sx,sy) in product(pairs, repeat=2):
        d,h = dx+sx, dy+sy
        assert 2*max(h,d) <= 3*min(h,d)
        if d < h:
            assert h < 2*d
        if d == h and d > 0:
            assert 1+2*d-3 < 2*(1+d)-2
        count += 1
    return count


def check_overlaps():
    count = 0
    for a,c,d,gain in product(range(1,12),range(1,7),range(1,24),range(-3,4)):
        for b,cg in [(1,-1),(2,1),(3,3)]:
            target = 2*d-2-c-cg
            if 2*d+gain < max(d,target):
                continue
            w = a+c+b+cg
            end = max(d,target)
            for jump in range(1,w+2):
                current = d
                high = a+b+current+w
                while current < end:
                    current = min(end,current+jump)
                    assert a+b+current <= high+1
                    high = max(high,a+b+current+w)
                assert power(a+b+d,high)
                count += 1
    return count


if __name__ == "__main__":
    print("No-gap star single-direction exceptions:",check_bands())
    print("Four-cut possible exceptions (j,g1,g2,c):",test_four())
    print("Distance contribution rows:",check_ratio())
    print("Absorption windows:",check_overlaps())
