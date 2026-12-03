"""Exact small-ring arithmetic for the two exceptional integer shore menus."""
from itertools import combinations_with_replacement


def dy(n):
    return n>=4 and n&(n-1)==0


def sums(types):
    totals={0}
    for menu in types:
        totals={x+y for x in totals for y in menu}
    return totals


original={4,7,8,9,14}
assert not any(dy(x+6) for x in original)
assert not any(dy(x+y+7) for x in original for y in original)
A=original|{10}
B={1}|{x+2 for x in A}
C={1}|{x+y+3 for x in A for y in B}
D={x+2 for x in A|B}
types=(A,B,C,D)
miss=set()
for n in (1,2,3):
    for ids in combinations_with_replacement(range(4),n):
        s=sums(types[i] for i in ids)
        if n==3:
            assert set(range(16,39))<=s
        else:
            miss.update((ids,k) for k in range(n+3) if not any(dy(x+k) for x in s))
assert miss=={((0,),3),((0,1),4),((1,),1),((2,),1)}
assert all(min(t)<=4 and t&{14,15,16} for t in types)
print("Original menu excluded; enlarged menu closes on four types, 14 small rings and 20 triples.")
