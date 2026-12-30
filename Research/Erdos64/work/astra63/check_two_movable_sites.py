"""Finite tests of the three delicate local arguments. No external modules."""
from itertools import combinations

exceptions = []
for n in range(3, 513):
    h = (n-1)//2
    for b in range(1, 1+n//2):
        a = n-b
        eligible = {(x+i)%n for x in (0,a) for i in (-h,h)}-{0,a}
        if len(eligible)<2:
            exceptions.append((a,b,sorted(eligible)))
assert exceptions == [(2,1,[1]), (4,2,[2])]
print("Parallel exceptions through total length 512", exceptions)

local = 0
expanded = 0
for n in range(3, 16):
    h = (n-1)//2
    for nc in range(3,n+1):
        for positions in combinations(range(1,n),nc-1):
            corners = {0,*positions}
            mids = set(range(n))-corners
            for w in [-1,*sorted(mids)]:
                eligible = mids-{w}
                if any((i+d)%n in corners for i in eligible for d in (-h,h)):
                    continue
                local += 1
                assert all(any((x+d)%n in corners for d in (-h,h)) for x in corners)
                if not eligible:
                    continue
                expanded += 1
                assert n%4 == 2 and all(i%2==1 for i in eligible)
                assert corners == set(range(0,n,2))-{w}
                for x,y in zip([0,*positions],[*positions,n]):
                    assert y-x in (2,4)
                    if y-x==4:
                        assert x+2 == w
print("Peripheral patterns through length 15",local,"with available sites",expanded)

turns = 0
for k in range(3,102,2):
    for j in range(1,k):
        # Start at corner zero. Choose the even logical arc to j.
        d = j if j%2==0 else k-j
        for w in range(-1,2*k):
            positions = {d-1,d+1}-{w}
            assert positions and all(p%2 and 0<p<2*d and abs(p-(2*d-p))==2
                                     for p in positions)
            turns += 1
print("Even logical arc tests",turns)
